// The keyboard: HeliBoard with Etesian's patches, sources in work/heliboard. The dependencies are upstream's.
plugins {
    alias(libs.plugins.android.application)
    alias(libs.plugins.kotlin.compose)
    alias(libs.plugins.kotlin.serialization)
}

val src = "../work/heliboard/app/src"

android {
    namespace = "helium314.keyboard.latin"
    compileSdk = 37
    ndkVersion = "28.2.13676358"

    defaultConfig {
        // Etesian's own id, so it installs beside HeliBoard and the phone's own keyboard.
        applicationId = "com.bompotis.etesian.keyboard"
        minSdk = 33
        targetSdk = 37
        // Releases pass the version (-PkeyboardVersion=1.2.3): versionCode 10203, so every release upgrades.
        val v = (project.findProperty("keyboardVersion") as String?) ?: "0.1.0"
        versionName = v
        versionCode = v.split(".").map { it.toInt() }.let { (a, b, c) -> a * 10000 + b * 100 + c }
        ndk { abiFilters += listOf("arm64-v8a", "x86_64") }
        proguardFiles(getDefaultProguardFile("proguard-android-optimize.txt"), "../work/heliboard/app/proguard-rules.pro")
    }

    sourceSets {
        getByName("main") {
            manifest.srcFile("$src/main/AndroidManifest.xml")
            java.setSrcDirs(listOf("$src/main/java"))
            kotlin.setSrcDirs(listOf("$src/main/java"))
            res.setSrcDirs(listOf("$src/main/res"))
            assets.setSrcDirs(listOf("$src/main/assets"))
        }
    }

    buildTypes {
        release {
            isMinifyEnabled = true
            isShrinkResources = false
        }
        debug { isMinifyEnabled = false }
    }
    buildFeatures {
        viewBinding = true
        buildConfig = true
        compose = true
    }
    externalNativeBuild { ndkBuild { path = file("$src/main/jni/Android.mk") } }
    // stored uncompressed: the ROM needs them so
    packaging { jniLibs { useLegacyPackaging = false } }
    compileOptions {
        isCoreLibraryDesugaringEnabled = false
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    testOptions { unitTests { isIncludeAndroidResources = true } }
    dependenciesInfo { includeInApk = false; includeInBundle = false }
    lint {
        // upstream's code as it is: its lint findings are not this build's to fail on
        abortOnError = false
        checkReleaseBuilds = false
    }
}

dependencies {
    // androidx
    implementation("androidx.core:core-ktx:1.17.0") // 1.18.0 requires minSdk 23
    implementation("androidx.recyclerview:recyclerview:1.4.0")
    implementation("androidx.autofill:autofill:1.3.0")
    implementation("androidx.viewpager2:viewpager2:1.1.0")

    // kotlin
    implementation("org.jetbrains.kotlinx:kotlinx-serialization-json:1.11.0")

    // compose
    coreLibraryDesugaring("com.android.tools:desugar_jdk_libs:2.1.5")
    implementation(platform("androidx.compose:compose-bom:2025.11.01")) // newer requires minSdk 23
    implementation("androidx.compose.material3:material3")
    implementation("androidx.compose.ui:ui-tooling-preview")
    implementation("androidx.navigation:navigation-compose:2.9.8")
    implementation("sh.calvin.reorderable:reorderable:3.1.0") // for easier re-ordering
    implementation("com.github.skydoves:colorpicker-compose:1.1.3") // for user-defined colors, newer requires minSdk 23


    // test
    testImplementation(kotlin("test"))
    testImplementation("junit:junit:4.13.2")
    testImplementation("org.jetbrains.kotlin:kotlin-test-junit")
    testImplementation("org.mockito:mockito-core:5.23.0")
    testImplementation("org.robolectric:robolectric:4.16.1")
    testImplementation("androidx.test:runner:1.7.0")
    testImplementation("androidx.test:core:1.7.0")
}
