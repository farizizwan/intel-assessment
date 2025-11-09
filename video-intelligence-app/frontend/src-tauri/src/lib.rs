// Learn more about Tauri commands at https://tauri.app/develop/calling-rust/
#[tauri::command]
fn greet(name: &str) -> String {
    format!("Hello, {}! Welcome to Video Intelligence!", name)
}

#[tauri::command]
fn open_file_dialog() -> Result<Option<String>, String> {
    // For Tauri v2, file dialogs should be called from JavaScript side using @tauri-apps/plugin-dialog
    // This is a simple implementation that returns a placeholder
    // The actual file selection happens in the frontend using the plugin
    Err("Please use @tauri-apps/plugin-dialog from the frontend".to_string())
}

#[cfg_attr(mobile, tauri::mobile_entry_point)]
pub fn run() {
    tauri::Builder::default()
        .invoke_handler(tauri::generate_handler![greet, open_file_dialog])
        .setup(|app| {
            if cfg!(debug_assertions) {
                app.handle().plugin(
                    tauri_plugin_log::Builder::default()
                        .level(log::LevelFilter::Info)
                        .build(),
                )?;
            }
            Ok(())
        })
        .run(tauri::generate_context!())
        .expect("error while running tauri application");
}
