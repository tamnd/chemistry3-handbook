/* S14, chapter 1: two tiles, and the first guess for the way in which their atoms hold. The rules are in figure.yaml. The still
   twin is figs/S14/s14-01-choose-two-elements.py. */
chbFigure("choose-two-elements", (function () {
  var W = 400, H = 176, METAL = "#0D9488", NON = "#B45309", PLUS = "#BE123C", MINUS = "#1D4ED8", MARK = "#0F6868";
  var NAME = ["Na", "Mg", "Cu", "H", "O", "Cl", "Ar"], WAYS = ["none", "give", "share", "pool"];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, size) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="middle"' + (size ? ' style="font-size:' + size + 'px"' : "") + ">" + s + "</text>";
  }
  function tile(x, n, vi) {
    var metal = n <= 3, hex = metal ? METAL : NON;
    return '<rect fill="' + hex + '" fill-opacity="0.18" stroke-width="1.5" ' + ink("stroke", hex) + ' x="' + (x - 24) + '" y="44" width="48" height="48" rx="4"/>' +
      text("lab", x, 75, NAME[n - 1], 20) + text("lab", x, 110, metal ? (vi ? "kim loại" : "metal") : (vi ? "phi kim" : "non-metal"));
  }
  function ball(x, y, r, plus) {
    var s = 0.5 * r, w = Math.max(1.4, 0.2 * r), hex = plus ? PLUS : MINUS;
    return '<circle fill="' + hex + '" cx="' + x + '" cy="' + y + '" r="' + r + '"/><line stroke="#fff" stroke-width="' + w + '" x1="' + (x - s) + '" y1="' + y + '" x2="' + (x + s) + '" y2="' + y + '"/>' +
      (plus ? '<line stroke="#fff" stroke-width="' + w + '" x1="' + x + '" y1="' + (y - s) + '" x2="' + x + '" y2="' + (y + s) + '"/>' : "");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var metals = (v.a <= 3 ? 1 : 0) + (v.b <= 3 ? 1 : 0), way = v.a === 7 || v.b === 7 ? 0 : metals === 1 ? 1 : metals === 0 ? 2 : 3;
      return { metals: metals, way: way, say: v.show ? WAYS[way] : "guess" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", i, j, x, y, first = v.a, second = v.b;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(tile(48, v.a, vi) + text("lab", 87, 74, "+") + tile(126, v.b, vi));
      out.push('<line class="axis" x1="164" y1="68" x2="188" y2="68"/><path fill="currentColor" d="M194 68l-8 -4v8z"/>');
      if (!v.show) { out.push(text("lab", 294, 86, "?", 54)); return out.join(""); }
      if (m.way === 1) {
        for (i = 0; i < 5; i++) for (j = 0; j < 3; j++) out.push(ball(226 + 34 * i, 36 + 34 * j, (i + j) % 2 ? 16 : 11, (i + j) % 2 === 0));
      } else if (m.way === 2) {
        out.push(text("lab", 244, 78, NAME[first - 1], 24) + text("lab", 344, 78, NAME[second - 1], 24));
        out.push('<circle fill="' + MARK + '" fill-opacity="0.12" stroke-width="1.2" stroke-dasharray="4 3" ' + ink("stroke", MARK) + ' cx="294" cy="70" r="26"/>' + ball(294, 60, 5.5, false) + ball(294, 80, 5.5, false));
      } else if (m.way === 3) {
        out.push('<rect fill="' + MINUS + '" fill-opacity="0.12" x="208" y="16" width="172" height="110" rx="8"/>');
        for (i = 0; i < 5; i++) for (j = 0; j < 3; j++) {
          x = 226 + 34 * i; y = 36 + 35 * j;
          out.push('<circle fill="var(--paper, #fff)" stroke-width="1.4" ' + ink("stroke", NON) + ' cx="' + x + '" cy="' + y + '" r="11"/>' + text("lab", x, y + 4.5, "+"));
        }
        [[243, 24], [277, 53], [312, 30], [345, 55], [372, 88], [260, 88], [294, 90], [328, 121], [226, 53], [243, 120], [311, 64], [345, 90], [362, 121], [345, 22], [294, 121]].forEach(function (p) { out.push(ball(p[0], p[1], 4, false)); });
      } else {
        out.push(text("lab", 236, 66, NAME[first - 1], 24) + text("lab", 352, 90, NAME[second - 1], 24));
        out.push('<line class="ref" x1="294" y1="24" x2="294" y2="122"/>');
      }
      out.push(text("lab", 294, 156, m.way === 0 ? (vi ? "không có liên kết" : "no bond") : m.way === 1 ? (vi ? "cho nhận" : "give") : m.way === 2 ? (vi ? "dùng chung" : "share") : (vi ? "góp chung" : "pool"), 15));
      return out.join("");
    },
  };
})());
