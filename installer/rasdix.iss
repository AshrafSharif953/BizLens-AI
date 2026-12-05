; Inno Setup script for the Rasdix Windows installer.
; Build: ISCC.exe /DAppVersion=0.58.5 installer\rasdix.iss   (run after pyinstaller, from the repo root)
#ifndef AppVersion
  #define AppVersion "0.0.0"
#endif

[Setup]
AppId={{6C1D6B3E-5A55-4E0B-9B52-0A5D1C000001}
AppName=Rasdix
AppVersion={#AppVersion}
AppPublisher=Rasdix
DefaultDirName={localappdata}\Programs\Rasdix
DefaultGroupName=Rasdix
PrivilegesRequired=lowest
OutputDir=..\dist
OutputBaseFilename=Rasdix-Setup-{#AppVersion}
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
DisableProgramGroupPage=yes
UninstallDisplayName=Rasdix
LicenseFile=..\LICENSE
#ifexist "..\assets\rasdix.ico"
SetupIconFile=..\assets\rasdix.ico
#endif

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Shortcuts:"

[Files]
Source: "..\dist\Rasdix\*"; DestDir: "{app}"; Flags: recursesubdirs createallsubdirs ignoreversion

[Icons]
Name: "{autoprograms}\Rasdix"; Filename: "{app}\Rasdix.exe"
Name: "{autodesktop}\Rasdix"; Filename: "{app}\Rasdix.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\Rasdix.exe"; Description: "Open Rasdix"; Flags: nowait postinstall skipifsilent
