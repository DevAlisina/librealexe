# librealexe

Native Android library for executable identity and child process compatibility.

## Requirements

- Android 10 (API 29) or newer
- arm64-v8a, armeabi-v7a, or x86_64

## Dependency

Add JitPack to the repositories in `settings.gradle.kts`:

```kotlin
dependencyResolutionManagement {
    repositories {
        google()
        mavenCentral()
        maven { url = uri("https://jitpack.io") }
    }
}
```

Add the library dependency, replacing `VERSION` with a published release tag:

```kotlin
implementation("com.github.DevAlisina:librealexe:VERSION")
```

The [releases](https://github.com/DevAlisina/librealexe/releases) also provide an AAR containing all supported ABIs, individual shared libraries, and SHA-256 checksums.

## Build

Use JDK 17 and the Android SDK with NDK r29 and CMake 3.22.1.

```sh
./gradlew assembleRelease
```

The Android archive is written to `build/outputs/aar/librealexe-release.aar`. For a standalone native build, set `ANDROID_NDK_HOME` and run `bash build.sh`.
