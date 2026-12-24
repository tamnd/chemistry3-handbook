/* F6, chapter 5: three desks and what each of them knew, step by step. See figure.yaml. */
chbFigure("tpo-who-knew", (function () {
  var W = 460, H = 262, ROW = [46, 104, 162], X0 = 150, DX = 46, BASE = 206;
  var DESK = [["Scheele", "Uppsala", "#7C5A3A"], ["Priestley", "England", "#6D3FA0"], ["Lavoisier", "Paris", "#A61E4D"]];
  // 0 nothing, 1 has heard of it, 2 has had the gas, 3 has said in print where it goes
  var KNOWS = [[2, 0, 0], [2, 2, 0], [2, 2, 1], [2, 2, 1], [2, 2, 2], [2, 2, 2], [2, 2, 3]];
  var PRINT = [[0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 1, 0], [0, 1, 1], [1, 1, 1], [1, 1, 1]];
  var WHEN = { en: ["before 1773", "1 Aug. 1774", "Oct. 1774", "March 1775", "April 1775", "1777", "1778"],
    vi: ["trước 1773", "1.8.1774", "10.1774", "3.1775", "4.1775", "1777", "1778"] };

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function x(i) { return X0 + 12 + DX * i; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { had: KNOWS[v.step].filter(function (k) { return k > 1; }).length, print: PRINT[v.step].reduce(function (a, b) { return a + b; }, 0), say: "s" + v.step };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", when = WHEN[vi ? "vi" : "en"];
      function words(p, q, text, more) { out.push('<text class="lab" x="' + t.f2(p) + '" y="' + t.f2(q) + '" ' + (more || "") + ">" + text + "</text>"); }
      function mark(p, q, level, hex) {
        if (level === 0) out.push('<line class="axis" x1="' + (p - 5) + '" y1="' + q + '" x2="' + (p + 5) + '" y2="' + q + '"/>');
        else if (level === 3) out.push('<rect x="' + (p - 10) + '" y="' + (q - 10) + '" width="20" height="20" ' + ink("fill", hex) + "/>");
        else out.push('<circle cx="' + p + '" cy="' + q + '" r="10" stroke-width="2.4" ' + (level === 1 ? 'fill="none" ' + ink("stroke", hex) : ink("fill", hex)) + "/>");
      }
      out.push('<rect class="ref" x="' + (x(v.step) - 21) + '" y="22" width="42" height="164" rx="6"/>');
      words(x(v.step), 15, when[v.step], 'text-anchor="middle" font-weight="bold"');
      DESK.forEach(function (d, k) {
        out.push('<text class="lab" x="8" y="' + (ROW[k] - 2) + '" font-weight="bold" ' + ink("fill", d[2]) + ">" + d[0] + "</text>");
        words(8, ROW[k] + 14, k === 1 && vi ? "Anh" : d[1]);
        for (var i = 0; i <= v.step; i++) {
          mark(x(i), ROW[k], KNOWS[i][k], d[2]);
          if (PRINT[i][k]) out.push('<line x1="' + (x(i) - 10) + '" y1="' + (ROW[k] + 15) + '" x2="' + (x(i) + 10) + '" y2="' + (ROW[k] + 15) + '" stroke-width="2.6" ' + ink("stroke", d[2]) + "/>");
        }
      });
      out.push('<line class="axis" x1="' + (x(0) - 14) + '" y1="190" x2="' + (x(6) + 14) + '" y2="190"/>');
      [[2, vi ? "đã có chất khí" : "had the gas"], [1, vi ? "đã nghe kể" : "had heard of it"], [3, vi ? "đã in: nó đi đâu khi cháy" : "said in print where it goes in a fire"]].forEach(function (e, i) {
        var p = [18, 150, 18][i], q = [BASE + 8, BASE + 8, BASE + 38][i];
        mark(p, q, e[0], "#6B7280");
        words(p + 17, q + 5, e[1]);
      });
      out.push('<line x1="292" y1="' + (BASE + 8) + '" x2="312" y2="' + (BASE + 8) + '" stroke-width="2.6" ' + ink("stroke", "#6B7280") + "/>");
      words(319, BASE + 13, vi ? "bài riêng đã công bố" : "own report is out");
      return out.join("");
    },
  };
})());
