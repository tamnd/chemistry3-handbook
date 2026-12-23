/* F4, chapter 13: the temporary name of an element from three digits. The roots of figs/F4/_f4_world.py. */
chbFigure("temporary-name-maker", (function () {
  var W = 420, H = 178;
  var ROOTS = ["nil", "un", "bi", "tri", "quad", "pent", "hex", "sept", "oct", "enn"];
  function digits(v) { return [v.a, v.b, v.c].map(function (x) { return Math.round(x); }); }
  // The letters that stay and those that fall out of each part: [kept, dropped].
  function parts(d) {
    var p = d.map(function (k, i) {
      var root = ROOTS[k];
      if (k === 9 && d[i + 1] === 0) return ["en", "n"];
      if (i === 2 && (k === 2 || k === 3)) return [root.slice(0, -1), "i"];
      return [root, ""];
    });
    p.push(["ium", ""]);
    return p;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = digits(v), z = 100 * d[0] + 10 * d[1] + d[2];
      var nn = (d[0] === 9 && d[1] === 0) || (d[1] === 9 && d[2] === 0), ii = d[2] === 2 || d[2] === 3;
      return { z: z, say: z <= 118 ? "named" : nn && ii ? "both" : nn ? "nn" : ii ? "ii" : "plain" };
    },
    draw: function (v, m, t) {
      var d = digits(v), p = parts(d);
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function text(x, y, s, size, extra) {
        out.push('<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" style="font-size:' + size + "px" + (extra || "") + '" text-anchor="middle">' + s + "</text>");
      }
      var w = 82, x0 = (W - 4 * w) / 2;
      p.forEach(function (part, i) {
        var x = x0 + i * w;
        if (i < 3) text(x + w / 2, 22, String(d[i]), 17);
        out.push('<rect class="' + (i < 3 ? "fill-soft" : "line") + '"' + (i < 3 ? "" : ' fill="none"') + ' x="' + (x + 2) + '" y="34" width="' + (w - 4) + '" height="34" rx="5"/>');
        text(x + w / 2, 56, part[0] + (part[1] ? '<tspan dy="9" dx="3" style="font-size:12px;opacity:0.7">' + part[1] + "</tspan>" : ""), 16);
        if (i < 3) text(x + w / 2, 88, ROOTS[d[i]].charAt(0), 13);
      });
      text(x0 + 3.5 * w, 88, t.lang === "vi" ? "đuôi" : "the ending", 12);
      var name = p.map(function (q) { return q[0]; }).join("");
      var symbol = d.map(function (k) { return ROOTS[k].charAt(0); }).join("");
      text(W / 2 - 55, 142, name, 21);
      out.push('<rect class="line" fill="none" x="' + (W / 2 + 92) + '" y="104" width="66" height="62" rx="3"/>');
      text(W / 2 + 125, 120, String(m.z), 12);
      text(W / 2 + 125, 150, symbol.charAt(0).toUpperCase() + symbol.slice(1), 24);
      return out.join("");
    },
  };
})());
