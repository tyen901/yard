// The Creator DLC terrain mods (optionals/terrain_*) are separate downloads: move them out of
// the release folder to .hemttout/terrains/@yard_terrain_* so `hemtt publish` doesn't upload
// them with YARD. Runs after archiving, so a local `hemtt release` zip still contains them;
// CI builds with --no-archive and packages its own zips.

let optionals = HEMTT_OUT.join("optionals");
if !optionals.is_dir() {
    return;
}

let terrains = HEMTT_RFS.join(".hemttout").join("terrains");
if terrains.exists() {
    terrains.remove_dir_all();
}
terrains.create_dir_all();

// HEMTT has already copied keys/ into each of them.
for mod in optionals.list() {
    print("Moving " + mod.file_name() + " to " + terrains);
    mod.move(terrains.join(mod.file_name()));
}
optionals.remove_dir();
