import os, sys, pathlib, shutil
import xml.etree.ElementTree as ET

# remove if exists, just in case
os.system("rm -r unpackaged/ app-original.apk app-patched.apk app-aligned.apk app-final.apk")

shutil.copy(sys.argv[1], "app-original.apk")

os.system("java -jar apktool.jar decode --output unpackaged app-original.apk")


# patch manifest

manifestPath = "unpackaged/AndroidManifest.xml"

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


# add smali patches
dirs = []

path = pathlib.Path("./unpackaged/")
for item in path.iterdir():
   if item.is_dir() and item.name.startswith("smali_classes"):
      print(item)
      dirs.append(item.name[len("smali_classes"):])
print(dirs)

if len(dirs) > 0:
   num = int(max(dirs, key=int))+1
else:
   num = 2
print(num)

shutil.copytree("patches/smali", os.path.join("unpackaged", "smali_classes"+str(num)))

# repackage
os.system("java -jar apktool.jar build --output app-patched.apk unpackaged")

# align and patch
os.system("zipalign -f -v 4 app-patched.apk app-aligned.apk")
os.system("apksigner sign --ks fakecall.keystore --out app-final.apk app-aligned.apk")

# cleanup
os.system("rm -r unpackaged/ app-original.apk app-patched.apk app-aligned.apk app-final.apk.idsig")
