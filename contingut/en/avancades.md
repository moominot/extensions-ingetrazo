# Early versions
New extensions and versions come out in our own catalog first. They reach IngeTrazo's manager once the official catalog has reviewed them.

{versions}

**Before you install one:** an extension is Python code with the same access to your computer as IngeTrazo, and early versions have not been through the official review. Install them only if you trust them.

## With the manager

For extensions that are **not in the official catalog yet**. You need IngeTrazo 0.6.3 or later, and you only add the catalog once.

1. Open **Extensions ▸ Manage extensions…**.
2. Press **Sources…** and then **Add catalog URL**.
3. Paste this address:

{cataleg}

4. Install the extension from the list and restart IngeTrazo.

## By hand

For a newer version of an extension that **is already in the official catalog**. In that case the manager always shows the official one, even when it is older.

1. Download the ZIP from the **Early** column of the table.
2. If you already have the extension, uninstall it from the manager.
3. Choose **Open plugins folder** in the extensions menu, then close IngeTrazo.
4. Unzip it there. You should end up with, for example, `plugins/asset_manager/__init__.py`, with no folder in between.
5. Open IngeTrazo again.

The manager does not update extensions installed by hand. To go back to the official version, replace it from the manager.

## Found a bug?

Report it under **Issues** in the extension's repository, with your IngeTrazo version and the extension's. The link is at the foot of each manual.
