package com.icrmahin.iriqode.icons;

import com.intellij.openapi.diagnostic.Logger;
import com.intellij.openapi.util.IconLoader;
import com.intellij.openapi.vfs.VirtualFile;

import javax.swing.Icon;
import java.awt.Component;
import java.awt.Graphics;
import java.awt.Graphics2D;
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.Locale;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

final class IriqodeIconRegistry {
    private static final Logger LOG = Logger.getInstance(IriqodeIconRegistry.class);
    private static final String MAP_RESOURCE = "/icons/iriqode-icon-map.tsv";
    private static final Map<String, String> ICON_PATHS = new ConcurrentHashMap<>();
    private static final Map<String, String> FILE_NAMES = new ConcurrentHashMap<>();
    private static final Map<String, String> FILE_EXTENSIONS = new ConcurrentHashMap<>();
    private static final Map<String, String> FOLDER_NAMES = new ConcurrentHashMap<>();
    private static final Map<String, String> FOLDER_NAMES_EXPANDED = new ConcurrentHashMap<>();
    private static final Map<String, String> DEFAULTS = new ConcurrentHashMap<>();
    private static final Map<String, Icon> ICON_CACHE = new ConcurrentHashMap<>();

    static {
        loadMappings();
    }

    private IriqodeIconRegistry() {}

    private static void loadMappings() {
        try (InputStream stream = IriqodeIconRegistry.class.getResourceAsStream(MAP_RESOURCE)) {
            if (stream == null) {
                LOG.error("IRIQODE icon map is missing: " + MAP_RESOURCE);
                return;
            }
            try (BufferedReader reader = new BufferedReader(
                    new InputStreamReader(stream, StandardCharsets.UTF_8))) {
                String line;
                while ((line = reader.readLine()) != null) {
                    if (line.isBlank() || line.startsWith("#")) {
                        continue;
                    }
                    String[] parts = line.split("\t", 3);
                    if (parts.length < 2) {
                        continue;
                    }
                    switch (parts[0]) {
                        case "I" -> {
                            if (parts.length == 3) ICON_PATHS.put(parts[1], parts[2]);
                        }
                        case "N" -> {
                            if (parts.length == 3) putName(FILE_NAMES, parts[1], parts[2]);
                        }
                        case "E" -> {
                            if (parts.length == 3) {
                                FILE_EXTENSIONS.put(parts[1].toLowerCase(Locale.ROOT), parts[2]);
                            }
                        }
                        case "D" -> {
                            if (parts.length == 3) putName(FOLDER_NAMES, parts[1], parts[2]);
                        }
                        case "X" -> {
                            if (parts.length == 3) putName(FOLDER_NAMES_EXPANDED, parts[1], parts[2]);
                        }
                        case "Z" -> {
                            if (parts.length == 3) DEFAULTS.put(parts[1], parts[2]);
                        }
                        default -> {
                            LOG.warn("Unknown IRIQODE icon-map row type: " + parts[0]);
                        }
                    }
                }
            }
        } catch (IOException exception) {
            LOG.error("Could not read the bundled IRIQODE icon map", exception);
        }
    }

    private static void putName(Map<String, String> map, String name, String iconId) {
        map.put(name, iconId);
        map.putIfAbsent(name.toLowerCase(Locale.ROOT), iconId);
    }

    static Icon fileIcon(VirtualFile file) {
        String name = file.getName();
        String iconId = FILE_NAMES.get(name);
        if (iconId == null) {
            iconId = FILE_NAMES.get(name.toLowerCase(Locale.ROOT));
        }
        if (iconId == null && file.getExtension() != null) {
            iconId = FILE_EXTENSIONS.get(file.getExtension().toLowerCase(Locale.ROOT));
        }
        if (iconId == null) {
            iconId = DEFAULTS.get("file");
        }
        return loadIcon(iconId);
    }

    static Icon folderIcon(VirtualFile directory, boolean projectRoot, boolean open) {
        String iconId;
        if (projectRoot) {
            iconId = DEFAULTS.get(open ? "rootFolderExpanded" : "rootFolder");
        } else {
            String name = directory.getName();
            if (open) {
                iconId = FOLDER_NAMES_EXPANDED.get(name);
                if (iconId == null) {
                    iconId = FOLDER_NAMES_EXPANDED.get(name.toLowerCase(Locale.ROOT));
                }
            } else {
                iconId = FOLDER_NAMES.get(name);
                if (iconId == null) {
                    iconId = FOLDER_NAMES.get(name.toLowerCase(Locale.ROOT));
                }
            }
            if (iconId == null) {
                iconId = DEFAULTS.get(open ? "folderExpanded" : "folder");
            }
        }
        return loadIcon(iconId);
    }

    private static Icon loadIcon(String iconId) {
        if (iconId == null) {
            return null;
        }
        String path = ICON_PATHS.get(iconId);
        if (path == null) {
            return null;
        }
        Icon cached = ICON_CACHE.get(path);
        if (cached != null) {
            return cached;
        }
        try {
            Icon loaded = IconLoader.getIcon(path, IriqodeIconRegistry.class);
            Icon sized = new FixedSizeIcon(loaded, 16, 16);
            Icon previous = ICON_CACHE.putIfAbsent(path, sized);
            return previous == null ? sized : previous;
        } catch (RuntimeException exception) {
            LOG.warn("Unable to load IRIQODE icon: " + path, exception);
            return null;
        }
    }

    private static final class FixedSizeIcon implements Icon {
        private final Icon delegate;
        private final int width;
        private final int height;

        private FixedSizeIcon(Icon delegate, int width, int height) {
            this.delegate = delegate;
            this.width = width;
            this.height = height;
        }

        @Override
        public int getIconWidth() {
            return width;
        }

        @Override
        public int getIconHeight() {
            return height;
        }

        @Override
        public void paintIcon(Component component, Graphics graphics, int x, int y) {
            int sourceWidth = Math.max(1, delegate.getIconWidth());
            int sourceHeight = Math.max(1, delegate.getIconHeight());
            Graphics2D copy = (Graphics2D) graphics.create();
            copy.translate(x, y);
            copy.scale((double) width / sourceWidth, (double) height / sourceHeight);
            delegate.paintIcon(component, copy, 0, 0);
            copy.dispose();
        }
    }
}
