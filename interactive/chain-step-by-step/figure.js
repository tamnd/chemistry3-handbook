/* T4, chapter 9: the chain of ethane, one step at a time, for the two radicals of one start. Step 1 breaks a bond between two carbon atoms, step 2 turns both
   methyl radicals into ethyl radicals. After that an odd step gives ethene, and an even step gives hydrogen. The piles at the right count the molecules. */
chbFigure("chain-step-by-step", (function () {
  var W = 440, H = 300, X = 128, Y = 178, A = 86, B = 62, GREEN = "#0F6868", GREY = "#465B73", BROWN = "#8F5B00", BLUE = "#2F6FB0";
  function ink(kind, hex, more) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + (more ? ";" + more : "") + '"'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = v.step, turns = Math.max(0, Math.floor((s - 2) / 2));
      return { ethane: s === 0 ? 0 : s === 1 ? 1 : 3 + 2 * turns, methane: s < 2 ? 0 : 2, ethene: 2 * Math.max(0, Math.floor((s - 1) / 2)), hydrogen: 2 * turns,
        radicals: s === 0 ? 0 : 2, say: s === 0 ? "quiet" : s === 1 ? "methyl" : s % 2 ? "atom" : "ethyl" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = v.step, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function words(x, y, w, more, side) { out.push('<text class="lab" text-anchor="' + (side || "middle") + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '" ' + (more || "") + ">" + w + "</text>"); }
      function at(deg) { var a = deg * Math.PI / 180; return [X + A * Math.cos(a), Y - B * Math.sin(a)]; }
      function arrow(points, on, hex) {
        var n = points.length, p = points[n - 1], q = points[Math.max(0, n - 3)], u = Math.atan2(p[1] - q[1], p[0] - q[0]);
        out.push('<path d="M' + points.map(function (r) { return t.f2(r[0]) + " " + t.f2(r[1]); }).join(" L") + '" fill="none" stroke-width="' + (on ? 5 : 2) + '" ' + ink("stroke", hex) + "/>");
        out.push('<path d="M' + [[p[0] + 5 * Math.cos(u), p[1] + 5 * Math.sin(u)], [p[0] + 9 * Math.cos(u + 2.5), p[1] + 9 * Math.sin(u + 2.5)], [p[0] + 9 * Math.cos(u - 2.5), p[1] + 9 * Math.sin(u - 2.5)]]
          .map(function (r) { return t.f2(r[0]) + " " + t.f2(r[1]); }).join(" L") + ' Z" ' + ink("fill", hex) + "/>");
      }
      function arc(from, to, on) { var p = [], k, q; for (k = 0; k <= 24; k++) { q = at(from + (to - from) * k / 24); p.push(q); } arrow(p, on, GREEN); }
      function radical(x, y, w, on) {
        if (on) { out.push('<ellipse cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" rx="46" ry="19" fill="' + GREEN + '" opacity="0.18"/>'); }
        words(x, y + 5, w, 'style="font-size:15px' + (on ? "" : ";opacity:0.45") + '"');
      }
      // the start, above the wheel
      radical(56, 34, "C₂H₆", s === 0);
      radical(160, 34, "2 CH₃•", s === 1);
      arrow([[86, 34], [106, 34]], s === 1, GREY);
      arrow([[156, 56], [140, 92]], s === 2, GREY);
      words(166, 78, "− 2 CH₄", 'style="font-size:13px"', "start");
      // the wheel
      radical(X, Y - B, "2 C₂H₅•", s >= 2 && s % 2 === 0);
      radical(X, Y + B, "2 H•", s >= 3 && s % 2 === 1);
      arc(52, -52, s >= 3 && s % 2 === 1);
      arc(232, 128, s >= 4 && s % 2 === 0);
      words(X + 14, Y - 6, "− 2 C₂H₄", 'style="font-size:13px"', "start");
      words(X - 14, Y + 14, "− 2 H₂", 'style="font-size:13px"', "end");
      // the piles
      [[GREY, vi ? "ethane đã dùng" : "ethane used", m.ethane], [BROWN, "methane", m.methane], [GREEN, "ethene", m.ethene], [BLUE, "hydrogen", m.hydrogen]].forEach(function (p, i) {
        var y = 40 + 66 * i, k;
        words(258, y - 8, p[1] + ": " + p[2], 'style="font-size:14px"', "start");
        for (k = 0; k < p[2]; k++) { out.push('<circle cx="' + t.f2(265 + 14 * (k % 11)) + '" cy="' + t.f2(y + 6 + 14 * Math.floor(k / 11)) + '" r="5.5" fill="' + p[0] + '" fill-opacity="0.45" stroke="' + p[0] + '"/>'); }
      });
      return out.join("");
    }
  };
})());
