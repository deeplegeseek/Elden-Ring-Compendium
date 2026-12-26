#ifndef PackageRoot
#define PackageRoot "..\..\..\work\release101public"
#endif
[Setup]
AppId={{10C170A9-3980-4FB8-AD56-34CC70B9F9E0}
AppName=法环研习录
AppVersion=1.01
AppVerName=法环研习录 1.01
VersionInfoVersion=1.1.0.0
DefaultDirName={localappdata}\Programs\RingDesk
DefaultGroupName=法环研习录
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
AllowNoIcons=yes
DisableProgramGroupPage=yes
DisableWelcomePage=no
DisableDirPage=no
UninstallDisplayIcon={app}\法环研习录.exe
SetupIconFile=..\elden_loot.ico
OutputDir=..\..
OutputBaseFilename=法环研习录-1.01-Windows-x64-安装包
WizardStyle=modern
Compression=lzma2/fast
SolidCompression=no
CloseApplications=yes
RestartApplications=no
SetupLogging=no
[Languages]
Name: "zhcn"; MessagesFile: "ChineseSimplified.isl"
Name: "en"; MessagesFile: "compiler:Default.isl"
[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; Flags: unchecked
[Files]
Source: "{#PackageRoot}\dist\RingDesk\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs
Source: "{#PackageRoot}\resources\*"; DestDir: "{app}\resources"; Flags: ignoreversion recursesubdirs
Source: "使用说明.txt"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#PackageRoot}\atlas.pack"; DestDir: "{app}"; Flags: ignoreversion nocompression
[Icons]
Name: "{group}\法环研习录"; Filename: "{app}\法环研习录.exe"; WorkingDir: "{app}"
Name: "{group}\使用说明"; Filename: "{app}\使用说明.txt"
Name: "{group}\卸载法环研习录"; Filename: "{uninstallexe}"
Name: "{userdesktop}\法环研习录（安装版）"; Filename: "{app}\法环研习录.exe"; WorkingDir: "{app}"; Tasks: desktopicon
[Run]
Filename: "{app}\法环研习录.exe"; Description: "启动法环研习录"; Flags: postinstall nowait skipifsilent
