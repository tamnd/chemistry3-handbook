/* F6, chapter 1: an ore is washed again and again; grade, recovery and the mass that is left. See figure.yaml. */
chbFigure("fcm-wash-the-ore", (function () {
  var W = 460, H = 250, X0 = 40, X1 = 250, Y0 = 200, UP = 170, TEAL = "#0F6868", RUST = "#B45309", GREEN = "#2E8B57", GREY = "#9CA3AF";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function after(n, v) {
    var green = 50 * Math.pow(v.keep / 100, n), stone = 950 * Math.pow(v.stone / 100, n);
    return { green: green, stone: stone, mass: green + stone, grade: green / (green + stone), recovery: green / 50 };
  }
  function x(n) { return X0 + n / 6 * (X1 - X0); }
  function y(u) { return Y0 - UP * u; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = after(v.n, v);
      return { grade: 100 * a.grade, recovery: 100 * a.recovery, mass: a.mass,
        say: v.n === 0 ? "start" : v.stone >= v.keep ? "same" : a.recovery < 0.75 ? "lost" : a.grade >= 0.5 ? "rich" : "good" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", i, a = after(v.n, v);
      function words(p, q, text, more) { out.push('<text class="lab" x="' + t.f2(p) + '" y="' + t.f2(q) + '" ' + (more || "") + ">" + text + "</text>"); }
      for (i = 0; i <= 5; i++) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(y(i / 5)) + '" x2="' + X1 + '" y2="' + t.f2(y(i / 5)) + '"/>');
        out.push('<text class="num" x="' + (X0 - 7) + '" y="' + t.f2(y(i / 5) + 4) + '" text-anchor="end">' + 20 * i + "</text>");
      }
      for (i = 0; i <= 6; i++) out.push('<text class="num" x="' + t.f2(x(i)) + '" y="' + (Y0 + 17) + '" text-anchor="middle">' + i + "</text>");
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/><line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + y(1) + '"/>');
      words((X0 + X1) / 2, H - 14, vi ? "số lần đãi" : "number of washings", 'text-anchor="middle"');
      words(X0 - 28, 18, vi ? "phần trăm" : "percent");
      [["recovery", RUST], ["grade", TEAL]].forEach(function (c) {
        var path = "";
        for (i = 0; i <= 6; i++) path += (i ? "L" : "M") + t.f2(x(i)) + " " + t.f2(y(after(i, v)[c[0]]));
        out.push('<path d="' + path + '" fill="none" stroke-width="1.2" stroke-dasharray="4 3" ' + ink("stroke", c[1]) + "/>");
        path = "";
        for (i = 0; i <= v.n; i++) path += (i ? "L" : "M") + t.f2(x(i)) + " " + t.f2(y(after(i, v)[c[0]]));
        if (v.n) out.push('<path d="' + path + '" fill="none" stroke-width="2.4" stroke-linejoin="round" ' + ink("stroke", c[1]) + "/>");
        if (c[0] === "grade") out.push('<circle cx="' + t.f2(x(v.n)) + '" cy="' + t.f2(y(a.grade)) + '" r="5" ' + ink("fill", c[1]) + "/>");
        else out.push('<rect x="' + t.f2(x(v.n) - 4.5) + '" y="' + t.f2(y(a.recovery) - 4.5) + '" width="9" height="9" ' + ink("fill", c[1]) + "/>");
      });
      out.push('<rect x="290" y="13" width="9" height="9" ' + ink("fill", RUST) + '/><circle cx="294.5" cy="37" r="5" ' + ink("fill", TEAL) + "/>");
      words(306, 22, vi ? "độ thu hồi" : "recovery");
      words(306, 41, vi ? "hàm lượng" : "grade");
      var full = 140, side = full * Math.sqrt(a.mass / 1000), part = side * a.grade, left = 290 + (full - side) / 2;
      out.push('<rect class="ref" x="290" y="' + (Y0 - full) + '" width="' + full + '" height="' + full + '"/>');
      out.push('<rect x="' + t.f2(left) + '" y="' + t.f2(Y0 - side) + '" width="' + t.f2(side) + '" height="' + t.f2(side - part) + '" fill="' + GREY + '"/>');
      out.push('<rect x="' + t.f2(left) + '" y="' + t.f2(Y0 - part) + '" width="' + t.f2(side) + '" height="' + t.f2(part) + '" fill="' + GREEN + '"/>');
      words(360, Y0 + 17, vi ? "xanh lục: malachite, xám: đá" : "green: malachite, grey: stone", 'text-anchor="middle"');
      return out.join("");
    },
  };
})());
