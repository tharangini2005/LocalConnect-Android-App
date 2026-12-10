# LocalConnect
Native Java Android demo. Copy app/src/main contents into an existing Empty Views Activity project with namespace com.localconnect.app. Merge these dependencies into app/build.gradle.kts:
```
implementation("androidx.room:room-runtime:2.6.1")
annotationProcessor("androidx.room:room-compiler:2.6.1")
implementation("com.squareup.retrofit2:retrofit:2.11.0")
implementation("com.squareup.retrofit2:converter-gson:2.11.0")
```
Sync and run. Optional: python backend/server.py; connect from Profile using http://10.0.2.2:8000/ on emulator or PC LAN IP on phone. Sample jobs only. Room persists saved jobs; profile and demo application IDs use SharedPreferences. Partial Telugu UI. Cleartext HTTP is for local development only. No production authentication or real applications. Android build not tested in this environment.
