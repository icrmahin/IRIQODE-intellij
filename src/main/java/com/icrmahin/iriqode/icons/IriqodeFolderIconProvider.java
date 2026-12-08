package com.icrmahin.iriqode.icons;

import com.intellij.ide.IconProvider;
import com.intellij.openapi.project.DumbAware;
import com.intellij.openapi.roots.ProjectFileIndex;
import com.intellij.openapi.roots.ProjectRootManager;
import com.intellij.openapi.util.Iconable;
import com.intellij.openapi.vfs.VirtualFile;
import com.intellij.psi.PsiDirectory;
import com.intellij.psi.PsiElement;

import javax.swing.Icon;

public final class IriqodeFolderIconProvider extends IconProvider implements DumbAware {
    @Override
    public Icon getIcon(PsiElement element, @Iconable.IconFlags int flags) {
        if (!(element instanceof PsiDirectory directory)) {
            return null;
        }

        VirtualFile file = directory.getVirtualFile();
        ProjectFileIndex index = ProjectRootManager.getInstance(directory.getProject()).getFileIndex();
        boolean projectRoot = index.isInContent(file) && file.equals(index.getContentRootForFile(file));
        boolean open = (flags & Iconable.ICON_FLAG_OPEN) != 0;

        return IriqodeIconRegistry.folderIcon(file, projectRoot, open);
    }
}
