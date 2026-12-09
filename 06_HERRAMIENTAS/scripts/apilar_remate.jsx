// Regla del editor (2026-12-07): alargar la frase de arriba y apilar el remate debajo, más grande y al mismo ancho.
// Uso (eval): apilarRemate(comp, [[arriba, remate], ...]) con números de bloque SUB · NN.
// Medidas del ejemplo del editor (056 «mantener tu cortisol / bajo control.»): remate 148 px, misma caja,
// línea base de abajo a ≈0,70 × tamaño del remate bajo la de arriba.
function apilarRemate(comp, pares, maxPx) {
    maxPx = maxPx || 200;
    var log = [];
    function capa(n) {
        var pre = "SUB · " + (n < 10 ? "0" + n : n) + " ";
        for (var i = 1; i <= comp.numLayers; i++) if (comp.layer(i).name.indexOf(pre) === 0 && comp.layer(i) instanceof TextLayer) return comp.layer(i);
        pre = "SUB · " + n + " ";
        for (var j = 1; j <= comp.numLayers; j++) if (comp.layer(j).name.indexOf(pre) === 0 && comp.layer(j) instanceof TextLayer) return comp.layer(j);
        return null;
    }
    // caja visual sin la puntuación final, en coordenadas de comp (x izq, x der) a escala de la capa
    function caja(L) {
        var st = L.property("Source Text"), doc = st.value, txt = doc.text;
        var limpio = txt.replace(/[\s.,;:!?¡¿…]+$/, "");
        var t = L.inPoint + 0.05;
        if (limpio !== txt) { doc.text = limpio; st.setValue(doc); }
        var r = L.sourceRectAtTime(t, false);
        if (limpio !== txt) { doc = st.value; doc.text = txt; st.setValue(doc); }
        var sc = L.property("Transform").property("Scale").value[0] / 100;
        var p = L.property("Transform").property("Position").value;
        return { l: p[0] + r.left * sc, r: p[0] + (r.left + r.width) * sc, w: r.width * sc, sc: sc, p: p };
    }
    for (var k = 0; k < pares.length; k++) {
        var A = capa(pares[k][0]), B = capa(pares[k][1]);
        if (!A || !B) { log.push("FALTA " + pares[k].join("+")); continue; }
        var ca = caja(A);
        var outA = A.outPoint, scB = B.property("Transform").property("Scale").value, fsB = B.property("Source Text").value.fontSize;
        // remate: escala 100, tamaño para igualar el ancho de la de arriba
        var tB = B.property("Transform");
        tB.property("Scale").setValue([100, 100, 100]);
        var st = B.property("Source Text"), d = st.value; d.fontSize = 100; st.setValue(d);
        var cb = caja(B);
        var size = Math.round(100 * ca.w / cb.w);
        var minPx = 1.3 * 90 * ca.sc; // el remate tiene que quedar claramente más grande que la de arriba
        if (size < minPx) {
            d = st.value; d.fontSize = fsB; st.setValue(d); tB.property("Scale").setValue(scB);
            log.push("SALTADO " + pares[k].join("+") + ": el remate es más largo que la de arriba (" + size + " px < " + Math.round(minPx) + ")");
            continue;
        }
        A.outPoint = B.outPoint;
        var tope = size > maxPx;
        if (tope) size = maxPx;
        d = st.value; d.fontSize = size; st.setValue(d);
        cb = caja(B);
        var y = ca.p[1] + 0.70 * size;
        // alinear borde izquierdo (o a la derecha si llegó al tope)
        var x = tope ? cb.p[0] + (ca.r - cb.r) : cb.p[0] + (ca.l - cb.l); // tope: alineado a la derecha (corrección del editor, 056 «al día?»)
        tB.property("Position").setValue([x, y, 0]);
        log.push(A.name + " / " + B.name + " → " + size + " px" + (tope ? " (tope, centrado)" : "") + " · y " + Math.round(y));
    }
    return log.join("\n");
}
