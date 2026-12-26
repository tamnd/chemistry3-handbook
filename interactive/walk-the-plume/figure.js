/* E2, chapter 12: how far the water and the solvent have walked under the yard; see figure.yaml. */
chbFigure("walk-the-plume", (function () {
  var W = 460, H = 250, X0 = 40, X1 = 440, YM = 158, LONG = 3000, VILLAGE = 2000, YEAR = 365 * 86400, GAPS = 0.30;
  var SLOWER = 1 + 1.85 * 4e-4 * Math.pow(10, 2.4) / GAPS;                                  // the retardation factor of ex:wst-slower
  var RED = "#BE123C", BLUE = "#0369A1", DARK = "#1F2328";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function px(m) { return X0 + (X1 - X0) * Math.min(m, LONG) / LONG; }
  function tongue(m, wide, hex, t) {                                                        // cut off at the edge of the map
    var up = [], low = [], k, s, h;
    for (k = 0; k <= 60; k++) {
      s = Math.min(m, LONG) * k / 60 / m;
      h = wide * Math.pow(Math.sin(Math.PI * Math.pow(0.06 + 0.94 * s, 0.62)), 0.7) || 0;
      up.push(t.f2(px(s * m)) + "," + t.f2(YM - h));
      low.unshift(t.f2(px(s * m)) + "," + t.f2(YM + h));
    }
    return '<polygon fill="' + hex + '" fill-opacity="0.35" stroke-width="1.2" ' + ink("stroke", hex) + ' points="' + up.concat(low).join(" ") + '"/>';
  }
  function soil(k, vi) {
    if (k >= -3.5) return vi ? "cát thô" : "coarse sand";
    if (k >= -4.5) return vi ? "cát" : "sand";
    return k >= -5.5 ? (vi ? "cát mịn" : "fine sand") : (vi ? "đất bột" : "silt");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var speed = Math.pow(10, v.soil) * v.slope / 1000 / GAPS * YEAR, water = speed * v.years, solvent = water / SLOWER;
      return { speed: speed, water: water / 1000, solvent: solvent / 1000, say: solvent >= VILLAGE ? "both" : water >= VILLAGE ? "water" : solvent >= 100 ? "way" : "near" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, wide = 5 + 27 * Math.sqrt(v.years / 50), drop = 1.6 * v.slope;
      out += '<path fill="none" stroke-width="2.2" ' + ink("stroke", BLUE) + ' d="M' + X0 + " " + 34 + "L" + X1 + " " + t.f2(34 + drop) + '"/>';
      out += '<path class="tick" fill="none" stroke-dasharray="3 3" d="M' + X0 + " 34H" + X1 + '"/>';
      out += text("num", X0, 22, vi ? "mực nước ngầm, vẽ dốc hơn thật" : "water table, drawn steeper than it is", "start");
      out += text("num", X1, 22, soil(v.soil, vi), "end");
      out += '<rect x="' + X0 + '" y="106" width="' + (X1 - X0) + '" height="104" fill="#E8CFA0" fill-opacity="0.35"/>';
      out += tongue(m.water * 1000, wide * 1.4, BLUE, t) + tongue(m.solvent * 1000, wide, RED, t);
      out += '<circle r="3.6" cx="' + X0 + '" cy="' + YM + '" ' + ink("fill", DARK) + "/>";
      [[-7, -40], [7, -44], [0, 40], [16, 36]].forEach(function (q) {                       // the houses of the village
        out += '<rect width="9" height="9" fill="#9CA3AF" stroke-width="1" ' + ink("stroke", DARK) + ' x="' + t.f2(px(VILLAGE) + q[0] - 4.5) + '" y="' + (YM + q[1] - 4.5) + '"/>';
      });
      out += text("num", px(VILLAGE), 99, vi ? "làng" : "village");
      out += '<rect x="' + X0 + '" y="86" width="12" height="9" fill="' + BLUE + '" fill-opacity="0.45"/>' + text("num", X0 + 17, 95, vi ? "nước" : "water", "start");
      out += '<rect x="' + (X0 + 72) + '" y="86" width="12" height="9" fill="' + RED + '" fill-opacity="0.45"/>' + text("num", X0 + 89, 95, vi ? "dung môi" : "solvent", "start");
      out += '<path class="axis" fill="none" d="M' + X0 + " 216H" + X1 + '"/>';
      for (k = 0; k <= 3; k++) out += '<line class="tick" x1="' + t.f2(px(1000 * k)) + '" y1="216" x2="' + t.f2(px(1000 * k)) + '" y2="221"/>' + text("num", px(1000 * k), 236, k < 3 ? t.num(k, 0) : t.num(k, 0) + " km", k < 3 ? "middle" : "end");
      return out;
    },
  };
})());
