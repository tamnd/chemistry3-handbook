/* Q2, chapter 2: two roads from the poorest to the best place of the map of water; see figure.yaml. */
chbFigure("walk-to-the-corner", (function () {
  /* energies of H2O, H2 and O2 in hartree: data/Q2/many-levels, water-map.csv. Rows HF, MP2, CCSD(T); columns STO-3G, cc-pVDZ, aug-cc-pVTZ, aug-cc-pVQZ */
  var DATA = [
    [[-74.965901, -1.117506, -147.634171], [-76.027054, -1.128746, -149.632265], [-76.061203, -1.133056, -149.682471], [-76.066676, -1.133509, -149.693072]],
    [[-75.006040, -1.130137, -147.744088], [-76.228667, -1.155218, -149.973183], [-76.328992, -1.165023, -150.120938], [-76.351918, -1.166740, -150.160430]],
    [[-75.023143, -1.137306, -147.753182], [-76.241305, -1.163669, -149.985830], [-76.342326, -1.172632, -150.141020], [-76.363587, -1.173864, -150.178682]]
  ], BEST = -263.9, KJ = 2625.4996;
  var ROAD = [[[0, 0], [0, 1], [0, 2], [0, 3], [1, 3], [2, 3]], [[0, 0], [1, 0], [2, 0], [2, 1], [2, 2], [2, 3]]];
  var SETS = ["STO-3G", "cc-pVDZ", "aug-cc-pVTZ", "aug-cc-pVQZ"], METHODS = ["HF", "MP2", "CCSD(T)"], W = 460, H = 250, X0 = 74, Y0 = 206, DX = 94, DY = 58;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function error(at) { var d = DATA[at[0]][at[1]]; return (d[0] - d[1] - d[2] / 2) * KJ - BEST; }
  function px(j) { return X0 + DX * (j + 0.5); }
  function py(i) { return Y0 - DY * (i + 0.5); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var road = ROAD[Math.round(v.road)], s = Math.round(v.step), e = error(road[s]), before = s ? error(road[s - 1]) : e;
      return { error: e, say: s === 0 ? "start" : s === 5 ? "corner" : Math.abs(e) > Math.abs(before) ? "worse" : "better" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", r = Math.round(v.road), s = Math.round(v.step), road = ROAD[r], colour = r ? "#BE123C" : "#6B7280", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, j, e, d = "", at;
      out += text("num", 6, 14, vi ? "sai số của năng lượng tạo nước từ hydro và oxy, kJ/mol" : "error of the energy of making water from its gases, kJ/mol", "start");
      for (i = 0; i < 3; i += 1) out += text("num", X0 - 8, py(i) + 4, METHODS[i], "end");
      for (j = 0; j < 4; j += 1) out += text("num", px(j), Y0 + 18, SETS[j]);
      for (i = 0; i < 3; i += 1) for (j = 0; j < 4; j += 1) out += '<rect x="' + (px(j) - DX / 2 + 2) + '" y="' + (py(i) - DY / 2 + 2) + '" width="' + (DX - 4) + '" height="' + (DY - 4) + '" rx="4" fill-opacity="0.12" stroke="none" ' + ink("fill", "#6B7280") + "/>";
      for (i = 0; i <= s; i += 1) d += (i ? "L" : "M") + (px(road[i][1]) + 22).toFixed(1) + " " + (py(road[i][0]) + 12).toFixed(1);
      if (s) out += '<path fill="none" stroke-width="3" d="' + d + '" ' + ink("stroke", colour) + "/>";
      for (i = 0; i <= s; i += 1) {
        at = road[i];
        e = error(at);
        out += '<circle cx="' + (px(at[1]) + 22) + '" cy="' + (py(at[0]) + 12) + '" r="' + (i === s ? 7 : 4) + '" ' + ink("fill", colour) + "/>";
        out += text("num", px(at[1]) - 14, py(at[0]) - 2, (Math.abs(e) < 0.5 ? "0" : (e > 0 ? "+" : "") + t.num(e, 0)));
      }
      out += text("num", X0 + 2 * DX, 244, vi ? "bộ hàm cơ sở lớn dần" : "larger sets");
      return out;
    },
  };
})());
