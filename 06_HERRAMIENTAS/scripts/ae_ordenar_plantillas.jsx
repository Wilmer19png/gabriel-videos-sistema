// Ordena GF_PLANTILLAS.aep: comps PL_ a 00_PLANTILLAS, el resto de comps a 01_PRECOMPS,
// footage copiado a 04_PLANTILLAS/AE/(Footage) y reenlazado, PNG de iconos copiados también a 04_PLANTILLAS/ICONOS.
// Borra carpetas vacías y guarda. Devuelve un resumen.
(function () {
  var P = app.project;
  var BASE = 'D:/BANCO DE PROYECTOS/21 Studios Workstation/Gabriel Videos/04_PLANTILLAS';
  function fold(n) {
    for (var i = 1; i <= P.numItems; i++) { var it = P.item(i); if (it instanceof FolderItem && it.name == n && it.parentFolder == P.rootFolder) return it; }
    return P.items.addFolder(n);
  }
  var F0 = fold('00_PLANTILLAS'), F1 = fold('01_PRECOMPS'), F2 = fold('02_FOOTAGE'), F3 = fold('03_SFX'), F4 = fold('04_IMAGENES'), F9 = fold('99_SOLIDOS');
  var dst = new Folder(BASE + '/AE/(Footage)'); if (!dst.exists) dst.create();
  var ico = new Folder(BASE + '/ICONOS'); if (!ico.exists) ico.create();
  var items = [], copied = 0, miss = [];
  for (var i = 1; i <= P.numItems; i++) items.push(P.item(i));
  for (var j = 0; j < items.length; j++) {
    var it = items[j];
    if (it instanceof CompItem) { it.parentFolder = (it.name.indexOf('PL_') == 0) ? F0 : F1; continue; }
    if (!(it instanceof FootageItem)) continue;
    if (it.mainSource instanceof SolidSource) { it.parentFolder = F9; continue; }
    if (it.footageMissing || !it.file) { miss.push(it.name); it.parentFolder = F2; continue; }
    var src = it.file, ext = String(src.name.split('.').pop()).toLowerCase();
    it.parentFolder = (ext == 'mp3' || ext == 'wav') ? F3 : ((ext == 'png' || ext == 'jpg' || ext == 'jpeg') ? F4 : F2);
    if (src.fsName.indexOf('04_PLANTILLAS') < 0) {
      var t = new File(dst.fsName + '/' + src.name);
      if (!t.exists) src.copy(t);
      it.replace(t); copied++;
    }
    if (String(src.name).indexOf('icono') >= 0) { var ti = new File(ico.fsName + '/' + src.name); if (!ti.exists) it.file.copy(ti); }
  }
  for (var k = P.numItems; k >= 1; k--) { var x = P.item(k); if (x instanceof FolderItem && x.numItems == 0) x.remove(); }
  P.save();
  var pl = []; for (var m = 1; m <= F0.numItems; m++) pl.push(F0.item(m).name);
  return { copied: copied, missing: miss, plantillas: pl };
})();
