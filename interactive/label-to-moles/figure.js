/* S15, chapter 9: a label turned from milligrams into millimoles, line by line. The words are in figure.yaml. The still twin is
   figs/S15/s15-09-label-to-moles.py. */
chbFigure("label-to-moles", (function () {
  var W = 400, H = 236, MARK = "#0F6868", DOT = "#B45309", GREY = "#6B7280", TOP = 44, STEP = 27;
  // The sign of each ion, the milligrams in one litre, and the molar mass in g/mol, in the order of the label.
  var LABEL = [["HCO\u2083\u207b", 244, 61.02], ["Ca\u00b2\u207a", 60, 40.08], ["SO\u2084\u00b2\u207b", 48, 96.06], ["Na\u207a", 23, 22.99],
    ["Cl\u207b", 20, 35.45], ["Mg\u00b2\u207a", 18, 24.31], ["K\u207a", 4, 39.10]];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, col) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (col ? " " + ink("fill", col) : "") + '>' + s + "</text>";
  }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function rect(x, y, w, h, hex, tint) {
    return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" rx="2" fill="' + hex + '" fill-opacity="' + tint + '" stroke-width="1" ' + ink("stroke", hex) + "/>";
  }
  function mmol(k) { return LABEL[k][1] / LABEL[k][2]; }
  function place(k, lines) {                                  // how many of the lines turned so far have more ions
    var n = 0, j;
    for (j = 0; j < lines; j++) if (mmol(j) > mmol(k)) n++;
    return n;
  }
  function hue(k) { return k === 2 ? DOT : k === 3 ? MARK : GREY; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = v.lines - 1;
      return { mg: LABEL[k][1], molar: LABEL[k][2], mmol: Math.round(100 * mmol(k)) / 100, say: k === 0 ? "start" : v.lines === 7 ? "all" : place(k, v.lines) < k ? "passed" : "turned" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", k, y, z;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(text("lab", 100, 18, vi ? "miligam trong 1\u00a0lít" : "milligrams in 1\u00a0litre") + text("lab", 312, 18, vi ? "milimol trong 1\u00a0lít" : "millimoles in 1\u00a0litre"));
      for (k = 0; k < 7; k++) {
        y = TOP + STEP * k;
        out.push(text("lab", 48, y + 4, LABEL[k][0], "end"));
        out.push(rect(54, y - 8, 84 * LABEL[k][1] / 244, 16, hue(k), 0.35) + text("lab", 60 + 84 * LABEL[k][1] / 244, y + 4, LABEL[k][1], "start"));
      }
      for (k = 0; k < v.lines; k++) {
        y = TOP + STEP * k;
        z = TOP + STEP * place(k, v.lines);
        out.push('<line stroke-width="' + (k === v.lines - 1 ? 2.4 : 1) + '" ' + ink("stroke", hue(k)) + ' x1="172" y1="' + y + '" x2="216" y2="' + z + '"/>');
        out.push(text("lab", 262, z + 4, LABEL[k][0], "end"));
        out.push(rect(268, z - 8, 84 * mmol(k) / 4, 16, hue(k), 0.35) + text("lab", 274 + 84 * mmol(k) / 4, z + 4, t.num(mmol(k), 2), "start"));
      }
      return out.join("");
    },
  };
})());
