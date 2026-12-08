plugins { id("org.jetbrains.intellij.platform") }
group = "com.icrmahin.iriqode"
version = providers.gradleProperty("pluginVersion").get()
dependencies { intellijPlatform { androidStudio("2026.2.3.6") } }
intellijPlatform {
    pluginConfiguration {
        id = "com.icrmahin.iriqode"
        name = "IRIQODE"
        version = project.version.toString()
        description = "A spectral dark and light theme for JetBrains IDEs."
        vendor { name = "icrmahin"; url = "https://github.com/icrmahin" }
        ideaVersion { sinceBuild = "262" }
    }
}
