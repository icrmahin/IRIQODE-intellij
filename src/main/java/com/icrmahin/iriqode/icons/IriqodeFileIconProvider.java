package com.icrmahin.iriqode.icons;

import com.intellij.ide.FileIconProvider;
import com.intellij.openapi.project.Project;
import com.intellij.openapi.util.Iconable;
import com.intellij.openapi.vfs.VirtualFile;

import javax.swing.Icon;

public final class IriqodeFileIconProvider implements FileIconProvider {
    @Override
    public Icon getIcon(VirtualFile file, @Iconable.IconFlags int flags, Project project) {
        if (file.isDirectory()) {
            return null;
        }
        return IriqodeIconRegistry.fileIcon(file);
    }
}
