/* O3, chapter 4: the share of benzoic acid with one more proton against H0, with twenty molecules beside the curve. See figure.yaml. */
chbFigure("share-against-h-zero", (function () {
  var W = 460, H = 262, PK = -7.8, X0 = 46, X1 = 290, Y0 = 214, Y1 = 38, BLUE = "#1D4ED8", BROWN = "#B45309";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function ratio(h) { return Math.pow(10, PK - h); }
  function share(h) { return 100 * ratio(h) / (1 + ratio(h)); }
  function px(h) { return X0 + (X1 - X0) * (-4 - h) / 8; }
  function py(s) { return Y0 - (Y0 - Y1) * s / 100; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = share(v.h);
      return { share: s, ratio: ratio(v.h), say: Math.abs(v.h - PK) < 0.05 ? "half" : s < 2 ? "none" : s > 98 ? "all" : "swing" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], path = [], k, n = Math.round(m.share / 5);
      out.push(line(X0, Y0, X1 + 8, Y0), line(X0, Y0, X0, Y1 - 8));
      for (k = -12; k <= -4; k++) out.push(line(px(k), Y0, px(k), Y0 + 4), text("num", px(k), Y0 + 17, t.num(k, 0)));
      for (k = 0; k <= 100; k += 25) out.push(line(X0 - 4, py(k), X0, py(k)), text("num", X0 - 8, py(k) + 4, t.num(k, 0), "end"));
      for (k = -400; k >= -1200; k -= 10) path.push(t.f2(px(k / 100)) + "," + t.f2(py(share(k / 100))));
      out.push('<line stroke-width="1.2" stroke-dasharray="4 3" ' + ink("stroke", "#6B7280") + ' x1="' + t.f2(px(PK)) + '" x2="' + t.f2(px(PK)) + '" y1="' + Y0 + '" y2="' + t.f2(py(50)) + '"/>');
      out.push('<polyline fill="none" stroke-width="2.2" ' + ink("stroke", BLUE) + ' points="' + path.join(" ") + '"/>');
      out.push('<circle r="6" cx="' + t.f2(px(v.h)) + '" cy="' + t.f2(py(m.share)) + '" ' + ink("fill", BROWN) + "/>");
      out.push(text("lab", X0 - 38, 18, vi ? "phần có thêm proton, %" : "share with the proton, %", "start"));
      out.push(text("lab", (X0 + X1) / 2, 252, "H₀" + (vi ? " (càng sang phải acid càng mạnh)" : " (to the right: stronger acid)")));
      for (k = 0; k < 20; k++) {
        var x = 330 + 26 * (k % 5), y = 62 + 30 * Math.floor(k / 5), on = k < n;
        out.push('<circle r="11" stroke-width="1.6" fill-opacity="' + (on ? 0.35 : 0) + '" fill="' + BROWN + '" ' + ink("stroke", on ? BROWN : "#6B7280") + ' cx="' + x + '" cy="' + y + '"/>');
        if (on) out.push(line(x - 5, y, x + 5, y), line(x, y - 5, x, y + 5));
      }
      out.push(text("lab", 382, 192, n + (vi ? " trên 20 phân tử" : " of 20 molecules")), text("lab", 382, 210, vi ? "có thêm proton" : "have the proton"));
      return out.join("");
    },
  };
})());
