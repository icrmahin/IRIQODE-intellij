import org.gradle.api.tasks.Exec

plugins { id("org.jetbrains.intellij.platform") }

group = "com.icrmahin.iriqode"
version = providers.gradleProperty("pluginVersion").get()

dependencies {
    intellijPlatform {
        androidStudio("2026.2.3.6")
    }
}

val prepareIriqodeIcons by tasks.registering(Exec::class) {
    inputs.file(file("vendor/iriqode-icons/themes/nacre-file-icons.json"))
    inputs.dir(file("vendor/iriqode-icons/icons"))
    outputs.dir(file("src/main/resources/icons"))
    commandLine(
        providers.gradleProperty("pythonExecutable").orElse("python").get(),
        file("scripts/prepare_icons.py").absolutePath
    )
}

tasks.named("processResources") {
    dependsOn(prepareIriqodeIcons)
}

intellijPlatform {
    pluginConfiguration {
        id = "com.icrmahin.iriqode"
        name = "IRIQODE"
        version = project.version.toString()
        description = "A dark IDE theme with the original IRIQODE syntax palette and full-color file and folder icons."
        vendor {
            name = "icrmahin"
            email = "icrmahin@gmail.com"
            url = "https://github.com/icrmahin"
        }
        ideaVersion {
            sinceBuild = "262"
        }
    }
}
