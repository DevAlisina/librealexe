plugins {
    id("com.android.library") version "8.13.2"
    `maven-publish`
}

group = "com.github.DevAlisina"
version = providers.gradleProperty("releaseVersion")
    .orElse(providers.environmentVariable("VERSION"))
    .orElse("0.0.0-SNAPSHOT")
    .get()

android {
    namespace = "io.github.devalisina.librealexe"
    compileSdk = 36
    ndkVersion = "29.0.14206865"

    defaultConfig {
        minSdk = 29

        ndk {
            abiFilters += listOf("arm64-v8a", "armeabi-v7a", "x86_64")
        }
    }

    externalNativeBuild {
        cmake {
            path = file("CMakeLists.txt")
            version = "3.22.1"
        }
    }

    publishing {
        singleVariant("release")
    }
}

afterEvaluate {
    publishing {
        publications {
            register<MavenPublication>("release") {
                from(components["release"])
                groupId = project.group.toString()
                artifactId = "librealexe"
                version = project.version.toString()

                pom {
                    name.set("librealexe")
                    description.set("Native executable identity and child process compatibility for Android.")
                    url.set("https://github.com/DevAlisina/librealexe")
                }
            }
        }
    }
}
