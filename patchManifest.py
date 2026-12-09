import xml.etree.ElementTree as ET

def patchManifest(manifestPath):
   ET.register_namespace("android", "http://schemas.android.com/apk/res/android")
   android = "{http://schemas.android.com/apk/res/android}"

   tree = ET.parse(manifestPath)
   root = tree.getroot()

   # TODO: check if stuff exists first

   permission = ET.Element("uses-permission", {android+"name": "android.permission.MANAGE_OWN_CALLS"})
   root.append(permission)
   
   application = root.find("application")

   with open("patches/manifest.xml") as f:
      applicationAdditions = ET.fromstring(f.read())
   application.extend(applicationAdditions.find("application"))
   
   print(ET.tostring(root, encoding="unicode"))
   tree.write(manifestPath)
