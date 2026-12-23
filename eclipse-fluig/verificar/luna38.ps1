$ErrorActionPreference='Stop'
$ide="$HOME/FluigDev/Luna/eclipse"
$base=Join-Path (Split-Path -Parent $PSScriptRoot) 'luna-38'
$cfg="$base/teste-luna"
$build="$base/verificar/build"
[void](New-Item -ItemType Directory -Force -Path $cfg,$build)
$cp=(Get-ChildItem "$ide/plugins" -Filter '*.jar' | Where-Object Name -Match '^org.eclipse.(core.(resources|runtime|jobs|contenttype|filesystem)|equinox.(app|common|registry|preferences)|osgi|emf.(common|ecore|ecore.xmi))_' |ForEach-Object FullName) -join ';'
& 'C:/Program Files/Java/jdk-21/bin/javac.exe' --release 8 -encoding UTF-8 -cp $cp -d $build "$PSScriptRoot/Importar.java"
if($LASTEXITCODE){throw 'javac'}
@'
Manifest-Version: 1.0
Bundle-ManifestVersion: 2
Bundle-Name: Verificar projetos
Bundle-SymbolicName: local.fluig;singleton:=true
Bundle-Version: 1.0.0
Require-Bundle: org.eclipse.core.runtime,org.eclipse.core.resources,
 org.eclipse.equinox.app,org.eclipse.emf.ecore,org.eclipse.emf.common,
 org.eclipse.emf.ecore.xmi

'@ | Set-Content "$cfg/MF" -Encoding ascii
'<plugin><extension id="importar" point="org.eclipse.core.runtime.applications"><application><run class="local.fluig.Importar"/></application></extension></plugin>' |Set-Content "$build/plugin.xml" -Encoding ascii
& 'C:/Program Files/Java/jdk-21/bin/jar.exe' cfm "$cfg/local.jar" "$cfg/MF" -C $build .
if($LASTEXITCODE){throw 'jar'}
$uri=([uri]"$cfg/local.jar").AbsoluteUri
$bundles=Get-Content "$ide/configuration/org.eclipse.equinox.simpleconfigurator/bundles.info"
($bundles + "local.fluig,1.0.0,$uri,4,false")|Set-Content "$cfg/bundles.info" -Encoding ascii
$bc=([uri]"$cfg/bundles.info").AbsoluteUri
$ini=Get-Content "$ide/configuration/config.ini"
$ini -replace '^org.eclipse.equinox.simpleconfigurator.configUrl=.*$',"org.eclipse.equinox.simpleconfigurator.configUrl=$bc" |Set-Content "$cfg/config.ini" -Encoding ascii
& "$ide/eclipsec.exe" -clean -nosplash -configuration $cfg -data "$base/workspace-luna" -application local.fluig.importar -consolelog -vmargs "-Dprojetos=$base/projetos" -Dquantidade=38 -Xmx1024m |Tee-Object -FilePath "$base/importacao-luna.log"
exit $LASTEXITCODE


