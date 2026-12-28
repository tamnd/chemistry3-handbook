/* M2, chapter 8: conductivity of a metal and of a semiconductor against the temperature, with number of carriers and free path as bars. See figure.yaml. */
chbFigure("two-lines-that-cross", (function () {

  var W = 460, H = 272, K = 8.617333e-5, BLUE = "#6D28D9", RED = "#BE123C", COPPER = "#B45309", X0 = 48, X1 = 262, Y0 = 226, Y1 = 26, LOW = -5, HIGH = 5;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function px(T) { return X0 + (X1 - X0) * (T - 200) / 300; }
  function py(p) { return Y0 - (Y0 - Y1) * (Math.max(LOW, Math.min(HIGH, p)) - LOW) / (HIGH - LOW); }
  function number(g, T) { return Math.exp(-g / (2 * K) * (1 / T - 1 / 300)); }
  function lg(x) { return Math.log(x) / Math.LN10; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = number(v.g, v.T), l = 300 / v.T;
      return { metal: l, number: n, semi: n * l, say: v.T < 295 ? "cold" : v.T > 305 ? "hot" : "same" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", i, T, a = [], b = [], y, up = { "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "-": "⁻" };
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(line("axis", X0, Y0, X1 + 8, Y0), line("axis", X0, Y0, X0, Y1 - 6));
      for (i = -4; i <= 4; i += 2) out.push(line("axis", X0 - 4, py(i), X0, py(i)), text("num", X0 - 8, py(i) + 4, i === 0 ? "1" : "10" + String(i).split("").map(function (s) { return up[s]; }).join(""), "end"));
      [200, 300, 400, 500].forEach(function (p) { out.push(line("axis", px(p), Y0, px(p), Y0 + 4), text("num", px(p), Y0 + 17, String(p))); });
      out.push(text("lab", (X0 + X1) / 2, Y0 + 36, vi ? "nhiệt độ, K" : "temperature in K"), text("lab", 6, 14, vi ? "độ dẫn điện, bằng 1 ở 300 K" : "conductivity, 1 at 300 K", "start"));
      for (i = 0; i <= 60; i++) { T = 200 + 5 * i; a.push(t.f2(px(T)) + "," + t.f2(py(lg(300 / T)))); b.push(t.f2(px(T)) + "," + t.f2(py(lg(number(v.g, T) * 300 / T)))); }
      out.push('<polyline fill="none" stroke-width="2.4" ' + ink("stroke", BLUE) + ' points="' + a.join(" ") + '"/>');
      out.push('<polyline fill="none" stroke-width="2.4" ' + ink("stroke", RED) + ' points="' + b.join(" ") + '"/>');
      out.push(line("", px(v.T), Y0, px(v.T), Y1, ' stroke-width="1.2" stroke-dasharray="4 3" ' + ink("stroke", COPPER)));
      out.push('<circle r="4.5" ' + ink("fill", BLUE) + ' cx="' + t.f2(px(v.T)) + '" cy="' + t.f2(py(lg(m.metal))) + '"/>', '<circle r="4.5" ' + ink("fill", RED) + ' cx="' + t.f2(px(v.T)) + '" cy="' + t.f2(py(lg(m.semi))) + '"/>');
      /* the bars: number and free path as powers of ten, up from 1 or down from 1 */
      [[312, lg(1), BLUE, 0], [340, lg(m.metal), BLUE, 1], [392, lg(m.number), RED, 0], [420, lg(m.metal), RED, 1]].forEach(function (r) {
        y = py(r[1]);
        out.push('<rect x="' + (r[0] - 9) + '" width="18" y="' + t.f2(Math.min(y, py(0)) - 1) + '" height="' + t.f2(Math.abs(y - py(0)) + 2) + '" fill-opacity="' + (r[3] ? 0.4 : 0.9) + '" ' + ink("fill", r[2]) + "/>");
      });
      out.push(line("axis", 294, py(0), 440, py(0)));
      out.push(text("lab", 326, 14, vi ? "kim loại" : "metal"), text("lab", 406, 14, vi ? "bán dẫn" : "semiconductor"));
      out.push(text("lab", 366, Y0 + 17, vi ? "đậm: số hạt tải điện" : "dark: number"), text("lab", 366, Y0 + 36, vi ? "nhạt: quãng đường tự do" : "pale: free path"));
      return out.join("");
    },
  };
})());
