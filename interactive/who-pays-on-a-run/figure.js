/* B2, chapter 14: the shares of three payers against the time on a scale with powers of ten, and one line that moves; see figure.yaml. */
chbFigure("who-pays-on-a-run", (function () {
  var W = 460, H = 262, X0 = 48, X1 = 436, Y0 = 202, Y1 = 46, END = Math.log(1800), INKS = ["#86198F", "#0E7490", "#B45309"], GREY = "#6B7280";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function shares(v, time) {
    var p = 100 * Math.exp(-time / v.first), left = 100 * Math.exp(-time / v.second);
    return [p, left - p, 100 - left];
  }
  function px(time) { return X0 + (X1 - X0) * Math.log(time) / END; }
  function py(s) { return Y0 - (Y0 - Y1) * s / 100; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = shares(v, v.time), top = Math.max(s[0], s[1], s[2]);
      return { p: s[0], q: s[1], r: s[2], say: top === s[0] ? "stock" : top === s[1] ? "lactate" : "oxygen" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, x = px(v.time);
      var names = vi ? ["phosphocreatine", "lactate", "oxygen"] : ["phosphocreatine", "lactate", "oxygen"], at = [X0 + 14, X0 + 160, X0 + 260];
      for (k = 0; k <= 100; k += 25) out += line(k ? "grid" : "axis", X0, py(k), X1, py(k)) + text("num", X0 - 7, py(k) + 4, t.num(k, 0), "end");
      [[1, "1 s"], [3, "3 s"], [10, "10 s"], [30, "30 s"], [60, vi ? "1 ph" : "1 min"], [180, vi ? "3 ph" : "3 min"], [600, vi ? "10 ph" : "10 min"], [1800, vi ? "30 ph" : "30 min"]].forEach(function (r) {
        out += line("tick", px(r[0]), Y0, px(r[0]), Y0 + 4) + text("num", px(r[0]), Y0 + 18, r[1]);
      });
      out += line("", x, Y0, x, Y1, ' stroke-width="1" ' + ink("stroke", GREY));
      INKS.forEach(function (c, i) {
        var d = "", j;
        for (j = 0; j <= 120; j += 1) d += (j ? "L" : "M") + t.f2(X0 + (X1 - X0) * j / 120) + " " + t.f2(py(shares(v, Math.exp(END * j / 120))[i]));
        out += '<path fill="none" stroke-width="2.4" ' + ink("stroke", c) + ' d="' + d + '"/>';
        out += '<circle r="4.5" ' + ink("fill", c) + ' cx="' + t.f2(x) + '" cy="' + t.f2(py([m.p, m.q, m.r][i])) + '"/>';
        out += line("", at[i], 26, at[i] + 18, 26, ' stroke-width="3" ' + ink("stroke", c)) + text("num", at[i] + 24, 30, names[i], "start");
      });
      out += text("num", 6, 14, vi ? "phần ATP, %" : "share of the ATP, %", "start");
      return out + text("num", (X0 + X1) / 2, 246, vi ? "thời gian từ lúc bắt đầu" : "time from the start");
    },
  };
})());
