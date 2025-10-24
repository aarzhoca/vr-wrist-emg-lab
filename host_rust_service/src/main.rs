use axum::{routing::post, Router, Json};
use serde::Deserialize;
use std::net::SocketAddr;
use metrics_exporter_prometheus::{PrometheusBuilder, PrometheusHandle};
use metrics::{counter, histogram};
use std::time::{Duration, SystemTime, UNIX_EPOCH};

#[derive(Deserialize)]
struct Frame {
    /// Nanoseconds since device boot (optional, if available)
    device_time_ns: Option<u64>,
    /// Host receive time (ns) can be filled client-side for offline logs
    host_time_ns: Option<u64>,
    /// Sequence number for drop/dup detection
    seq: u64,
    /// Raw or preprocessed EMG vector
    emg: Vec<i16>,
    /// Optional IMU samples aligned to this frame
    imu: Option<[f32; 6]>,
}

async fn ingest(Json(frame): Json<Frame>) -> &'static str {
    let host_now = SystemTime::now().duration_since(UNIX_EPOCH).unwrap().as_nanos() as u64;
    let host_ts = frame.host_time_ns.unwrap_or(host_now);
    if let Some(dev_ts) = frame.device_time_ns {
        let latency_ms = (host_ts.saturating_sub(dev_ts)) as f64 / 1_000_000.0;
        histogram!("emg_pipeline_latency_ms").record(latency_ms);
    }
    counter!("emg_frames_total").increment(1);
    "ok"
}

fn metrics_router(handle: PrometheusHandle) -> Router {
    Router::new().route("/metrics", axum::routing::get(move || async move { handle.render() }))
}

#[tokio::main]
async fn main() {
    let builder = PrometheusBuilder::new();
    let handle = builder.install_recorder().expect("install recorder");

    let app = Router::new()
        .route("/ingest", post(ingest))
        .merge(metrics_router(handle));

    let addr = SocketAddr::from(([0, 0, 0, 0], 9090));
    println!("host_rust_service listening on {}", addr);
    axum::Server::bind(&addr).serve(app.into_make_service()).await.unwrap();
}
