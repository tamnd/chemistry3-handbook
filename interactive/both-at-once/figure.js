/* A3, chapter 7: two lines above, their sum below; see figure.yaml. */
chbFigure("both-at-once", (function () {
  var W = 460, H = 280, X0 = 20, X1 = 440, FAR = 0.04, ONE = "#1D4ED8", TWO = "#0F6868";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, extra) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function curve(hex, wide, d, extra) { return '<path fill="none" stroke-width="' + wide + '" ' + ink("stroke", hex) + (extra || "") + ' d="' + d + '"/>'; }
  function box(x, y, w, h, hex, light) {
    return '<rect x="' + x.toFixed(2) + '" y="' + y.toFixed(2) + '" width="' + w.toFixed(2) + '" height="' + h.toFixed(2) + '" ' + ink("fill", hex) + ' fill-opacity="' + light + '"/>';
  }
  function path(f, x0, x1, n, t) {
    var d = "", k, p;
    for (k = 0; k <= n; k++) { p = f(x0 + (x1 - x0) * k / n); d += (k ? "L" : "M") + t.f2(p[0]) + " " + t.f2(p[1]); }
    return d;
  }
  function hill(u) { var a = Math.PI * u; return Math.abs(a) < 1e-9 ? 1 : Math.pow(Math.sin(a) / a, 2); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var one = v.height === 0 || v.place === 1000;
      return { swell: one ? 0 : 1e4 / (v.place - 1000), left: one ? 100 : Math.round(1e8 * (1 - v.height) / (1 + v.height)) / 1e6,
        say: one ? "one" : v.place === 1025 ? "fused" : v.height === 1 ? "even" : "uneven" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k;
      function px(nu) { return X0 + (X1 - X0) * (nu - 950) / 350; }
      function qx(um) { return X0 + (X1 - X0) * um / 400; }
      out += line("grid", X0, 68, X1, 68);
      out += curve("#1F2328", 1.2, path(function (um) { return [qx(um), 68 - 21 * (Math.cos(2 * Math.PI * 0.1 * um) + v.height * Math.cos(2 * Math.PI * v.place * 1e-4 * um))]; }, 0, 400, 1600, t));
      out += line("axis", X0, 118, X1, 118);
      for (k = 0; k <= 400; k += 100) out += line("tick", qx(k), 118, qx(k), 122) + text(qx(k), 134, t.num(k, 0), k === 400 ? "end" : "middle");
      out += text(X0, 14, vi ? "đầu dò ghi được" : "written by the detector", "start") + text(X1, 14, vi ? "hiệu đường đi, µm" : "path difference, µm", "end");
      out += line("grid", X0, 248, X1, 248);
      out += curve(ONE, 1.8, path(function (nu) { return [px(nu), 248 - 80 * hill((nu - 1000) * FAR)]; }, 950, 1300, 500, t));
      if (v.height > 0) out += curve(TWO, 1.8, path(function (nu) { return [px(nu), 248 - 80 * v.height * hill((nu - v.place) * FAR)]; }, 950, 1300, 500, t));
      for (k = 950; k <= 1300; k += 50) out += line("tick", px(k), 248, px(k), 252) + (k % 100 === 0 ? text(px(k), 266, t.num(k, 0), k === 1300 ? "end" : "middle") : "");
      return out + text(X1, 158, vi ? "phổ, số sóng trên cm" : "spectrum, waves per cm", "end");
    },
  };
})());
