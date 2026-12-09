// Vuelca a JSON todas las capas de texto de las comps del proyecto abierto (para estudiar la diagramación).
// Uso (eval): var OUT='ruta/salida.json'; luego eval de este archivo. Devuelve resumen.
(function () {
  var P = app.project, res = [];
  function r2(x) { return Math.round(x * 100) / 100; }
  function arr(v) { if (v instanceof Array) { var o = []; for (var i = 0; i < v.length; i++) o.push(r2(v[i])); return o; } return r2(v); }
  // punto local de la capa -> coordenadas de comp (2D, sigue la cadena de padres)
  function toComp(L, p, t) {
    var cur = L, x = p[0], y = p[1];
    while (cur) {
      var tr = cur.property('Transform');
      var a = tr.property('Anchor Point').valueAtTime(t, false), s = tr.property('Scale').valueAtTime(t, false);
      var po; try { po = tr.property('Position').valueAtTime(t, false); } catch (e) { po = [tr.property('X Position').valueAtTime(t, false), tr.property('Y Position').valueAtTime(t, false)]; }
      var rot = 0; try { rot = cur.threeDLayer ? tr.property('Z Rotation').valueAtTime(t, false) : tr.property('Rotation').valueAtTime(t, false); } catch (e) {}
      var dx = (x - a[0]) * s[0] / 100, dy = (y - a[1]) * s[1] / 100, c = Math.cos(rot * Math.PI / 180), sn = Math.sin(rot * Math.PI / 180);
      x = dx * c - dy * sn + po[0]; y = dx * sn + dy * c + po[1];
      cur = cur.parent;
    }
    return [r2(x), r2(y)];
  }
  function worldScale(L, t) { var cur = L, s = 1; while (cur) { s *= cur.property('Transform').property('Scale').valueAtTime(t, false)[0] / 100; cur = cur.parent; } return r2(s * 100); }
  for (var i = 1; i <= P.numItems; i++) {
    var c = P.item(i); if (!(c instanceof CompItem)) continue;
    var nt = 0; for (var k = 1; k <= c.numLayers; k++) if (c.layer(k) instanceof TextLayer) nt++;
    if (nt == 0) continue;
    var roto = [];
    for (var k = 1; k <= c.numLayers; k++) { var R = c.layer(k); if (/^ROTO/.test(R.name)) roto.push({ idx: k, inP: R.inPoint, outP: R.outPoint }); }
    var layers = [];
    for (var k = 1; k <= c.numLayers; k++) {
      var L = c.layer(k); if (!(L instanceof TextLayer)) continue;
      var t = Math.min(L.outPoint - 0.01, L.inPoint + 1.2);
      var d = L.property('Source Text').value, rect = L.sourceRectAtTime(t, false);
      var tl = toComp(L, [rect.left, rect.top], t), br = toComp(L, [rect.left + rect.width, rect.top + rect.height], t);
      var behind = false; for (var q = 0; q < roto.length; q++) if (roto[q].idx < k && roto[q].inP < L.outPoint && roto[q].outP > L.inPoint) behind = true;
      var fx = []; var F = L.property('Effects'); if (F) for (var e = 1; e <= F.numProperties; e++) fx.push(F.property(e).name);
      var ok = {}; try { ok.just = String(d.justification); } catch (e) {}
      layers.push({ idx: k, name: L.name, text: String(d.text).replace(/\r/g, ' / '), font: d.font, size: d.fontSize, tracking: d.tracking,
        leading: (d.autoLeading ? 'auto' : d.leading), just: ok.just, fill: (function(){try{return d.applyFill?arr(d.fillColor):"none";}catch(e){return "?";}})(), stroke: d.applyStroke, faux: [d.fauxBold, d.allCaps, d.smallCaps], 
        inP: r2(L.inPoint), outP: r2(L.outPoint), scaleWorld: worldScale(L, t), op: r2(L.property('Transform').property('Opacity').valueAtTime(t, false)),
        bbox: [tl[0], tl[1], br[0], br[1]], parent: L.parent ? L.parent.name : '', threeD: L.threeDLayer, behindRoto: behind, fx: fx.join('/'),
        enabled: L.enabled });
    }
    res.push({ comp: c.name, id: c.id, w: c.width, h: c.height, dur: r2(c.duration), layers: layers });
  }
  var f = new File(OUT); f.encoding = 'UTF-8'; f.open('w'); f.write(JSON.stringify(res)); f.close();
  var s = []; for (var j = 0; j < res.length; j++) s.push(res[j].id + ' ' + res[j].comp + ': ' + res[j].layers.length);
  return s.join(' | ');
})();
