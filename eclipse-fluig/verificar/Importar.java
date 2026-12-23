package local.fluig;
import java.io.File;
import java.util.*;
import org.eclipse.core.resources.*;
import org.eclipse.core.runtime.*;
import org.eclipse.equinox.app.*;
import org.eclipse.emf.common.util.URI;
import org.eclipse.emf.ecore.resource.*;
import org.eclipse.emf.ecore.resource.impl.ResourceSetImpl;
import org.eclipse.emf.ecore.xmi.impl.XMIResourceFactoryImpl;
import org.eclipse.emf.ecore.util.EcoreUtil;
public class Importar implements IApplication {
 public Object start(IApplicationContext context)throws Exception{
  IWorkspace ws=ResourcesPlugin.getWorkspace();
  File raiz=new File(System.getProperty("projetos"));
  int ok=0;
  System.out.println("FLUIG STUDIO "+Platform.getBundle("com.totvs.tds.ecm.designer.eclipse").getVersion());
  for(File dir:raiz.listFiles()){
   File file=new File(dir,".project");
   if(!file.isFile() || !dir.getName().startsWith("Fluig_"))continue;
   IProjectDescription d=ws.loadProjectDescription(new Path(file.getAbsolutePath()));
   IProject p=ws.getRoot().getProject(d.getName());
   System.out.println("Workspace existing "+p.getName()+" "+p.exists());
   if(!p.exists()){
    d.setLocation(new Path(dir.getAbsolutePath()));
    p.create(d,null);
   }
   p.open(null);
   if(!dir.getCanonicalFile().equals(p.getLocation().toFile().getCanonicalFile()))throw new Exception("Local diferente "+dir);
   p.refreshLocal(IResource.DEPTH_INFINITE,null);
   if(!p.hasNature("com.totvs.tds.ecm.designer.nature"))throw new Exception("Natureza ausente "+p);
   File diagram=new File(dir,"workflow/diagrams/wf_"+dir.getName().substring(6)+".process");
   ResourceSet rs=new ResourceSetImpl();
   rs.getResourceFactoryRegistry().getExtensionToFactoryMap().put("process",new XMIResourceFactoryImpl());
   Resource model=rs.getResource(URI.createFileURI(diagram.getAbsolutePath()),true);
   EcoreUtil.resolveAll(model);
   if(!model.getErrors().isEmpty()||!model.getWarnings().isEmpty()||!EcoreUtil.UnresolvedProxyCrossReferencer.find(model).isEmpty()
     || !"BpmnProcess".equals(model.getContents().get(1).eClass().getName())||!"Diagram".equals(model.getContents().get(0).eClass().getName()))
     throw new Exception("XMI "+diagram+" "+model.getErrors()+model.getWarnings());
   System.out.println("XMI OK "+p.getName());
   ok++;
   model.unload();
  }
  org.eclipse.core.runtime.jobs.Job.getJobManager().join(ResourcesPlugin.FAMILY_AUTO_BUILD,null);
  ws.save(true,null);
  System.out.println("TOTAL "+ok);
  return ok==Integer.getInteger("quantidade",1)?EXIT_OK:Integer.valueOf(1);
 }
 public void stop(){}
}
