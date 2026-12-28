pluginManagement {
    repositories {
        google {
            content {
                includeGroupByRegex("com\\.android.*")
                includeGroupByRegex("com\\.google.*")
                includeGroupByRegex("androidx.*")
            }
        }
        // Google's mirror of Maven Central first: Maven Central itself answers 429 (too many requests) to GitHub's
        // shared runners. Maven Central stays as the fallback.
        maven("https://maven-central.storage-download.googleapis.com/maven2/") { name = "MavenCentralMirror" }
        mavenCentral()
        gradlePluginPortal()
    }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories {
        google()
        // Google's mirror of Maven Central first: Maven Central itself answers 429 (too many requests) to GitHub's
        // shared runners. Maven Central stays as the fallback.
        maven("https://maven-central.storage-download.googleapis.com/maven2/") { name = "MavenCentralMirror" }
        mavenCentral()
        // colorpicker-compose, which upstream uses
        maven("https://jitpack.io") { content { includeGroup("com.github.skydoves") } }
    }
}

rootProject.name = "Etesian Keyboard"
// The source is upstream's, in work/ (tools/fetch.sh): app/ holds only the build.
include(":app")
