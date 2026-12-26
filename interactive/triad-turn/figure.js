/* O2, chapter 14: the three side chains at work in chymotrypsin, at their places in the file 4CHA. See figure.yaml. */
chbFigure("triad-turn", (function () {
  var S = chbSpace, W = 460, H = 380, SCALE = 26, RAD = Math.PI / 180, RED = "#BE123C", MID = [1.6, 0.56, -0.3];
  // In units of 100 pm. The first letter is the unit (S, H, A), the rest is the name of the atom in the file.
  var AT = { HCA: [2.215, -2.452, -1.462], HCB: [1.791, -1.949, -0.034], HCG: [0.761, -0.865, 0.009], HND1: [1.044, 0.473, 0.001],
    HCD2: [-0.608, -1.001, -0.016], HCE1: [-0.096, 1.124, -0.012], HNE2: [-1.1, 0.27, 0.017], ACA: [6.669, 2.075, -0.616],
    ACB: [5.511, 2.235, 0.384], ACG: [4.22, 1.544, -0.022], AOD1: [3.192, 1.838, 0.596], AOD2: [4.197, 0.741, -0.968],
    SCA: [-3.543, 3.568, -1.499], SCB: [-3.399, 2.071, -1.215], SOG: [-3.434, 1.838, 0.169] };
  var BONDS = [["SCA", "SCB"], ["SCB", "SOG"], ["HCA", "HCB"], ["HCB", "HCG"], ["HCG", "HND1"], ["HCG", "HCD2"], ["HND1", "HCE1"], ["HCE1", "HNE2"], ["HCD2", "HNE2"],
    ["ACA", "ACB"], ["ACB", "ACG"], ["ACG", "AOD1"], ["ACG", "AOD2"]];

  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function part(a, b, s) { return [0, 1, 2].map(function (i) { return AT[a][i] + s * (AT[b][i] - AT[a][i]); }); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var open = Math.asin(Math.min(1, Math.abs(Math.cos(v.turn * RAD) * Math.cos(v.tilt * RAD)))) / RAD;
      return { open: open, say: open <= 10 ? "edge" : open >= 70 ? "face" : "way" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2 - 12, scale: SCALE }, out = [];
      function spot(p) { return S.place([p[0] - MID[0], p[1] - MID[1], p[2] - MID[2]], o); }
      function name(a, b, s, wide) {                                          // a word beyond the atom b, seen from a, always inside the picture
        var p = spot(AT[a]), q = spot(AT[b]), dx = q.x - p.x, dy = q.y - p.y, n = Math.hypot(dx, dy), u = n < 4 ? [0, -1] : [dx / n, dy / n];
        return text("lab", Math.max(wide, Math.min(W - wide, q.x + (wide + 6) * u[0])), Math.max(16, Math.min(H - 40, q.y + 4 + 18 * u[1])), s);
      }
      BONDS.forEach(function (b) {
        var p = spot(part(b[0], b[1], 0.19)), q = spot(part(b[0], b[1], 0.81));
        out.push({ z: (p.z + q.z) / 2, svg: '<line class="stick" style="stroke-width:' + t.f2(4 * (p.f + q.f) / 2) + ';stroke-linecap:round" x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) +
          '" y2="' + t.f2(q.y) + '"/>' });
      });
      [["SOG", "HNE2"], ["HND1", "AOD1"]].forEach(function (b) {
        var p = spot(part(b[0], b[1], 0.13)), q = spot(part(b[0], b[1], 0.87));
        out.push({ z: (p.z + q.z) / 2, svg: line("", p.x, p.y, q.x, q.y, ' stroke-width="2.4" stroke-dasharray="5 4" ' + ink("stroke", RED)) });
      });
      Object.keys(AT).forEach(function (k) {
        var q = spot(AT[k]), c = S.COLOURS[k[1]], r = SCALE * q.f * 0.32;
        out.push({ z: q.z, svg: '<circle class="atom" cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(r) + '" fill="' + c[0] + '"/>' + (k[1] === "C" ? "" : '<text class="symbol" x="' + t.f2(q.x) + '" y="' +
          t.f2(q.y + 0.4 * r) + '" font-size="' + t.f2(1.2 * r) + '" fill="' + c[1] + '" text-anchor="middle">' + k[1] + "</text>") });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out) + name("SCB", "SCA", "serine 195", 38) + name("HCB", "HCA", "histidine 57", 42) + name("ACB", "ACA", "aspartate 102", 46) +
        line("", 12, H - 16, 38, H - 16, ' stroke-width="2.4" stroke-dasharray="5 4" ' + ink("stroke", RED)) +
        text("lab", 46, H - 12, vi ? "serine đến vòng 282 pm, vòng đến aspartate 261 pm" : "serine to the ring 282 pm, the ring to aspartate 261 pm", "start");
    },
  };
})());
