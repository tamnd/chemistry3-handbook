/* F2, chapter 2: the air over five liquids, as a multiple of the lower limit for burning, at the temperature of the slider.
   ln p is linear in 1/T, through the vapour pressure at 20 °C and normal pressure at the boiling point. The still twin is
   figs/F2/f2-02-flash-and-room.py. */
chbFigure("flash-and-room", (function () {
  var W = 420, H = 262, X0 = 34, X1 = 322, Y0 = 220, Y1 = 26, MARK = "#0F6868";
  // name, kPa at 20 °C, boiling point in °C, lower limit in percent, measured flash point in °C, colour
  var LIST = [
    ["hexane", 17, 69, 1.1, -22, "#7A3E9D"], ["acetone", 24, 56, 2.5, -18, "#B3471B"], ["ethyl acetate", 10, 77, 2.2, -4, "#8A6A00"],
    ["ethanol", 5.8, 78, 3.3, 12, "#0F766E"], ["acetic acid", 1.5, 118, 4.0, 39, "#475569"],
  ];

  function share(f, t) {
    var a = 1 / 293.15, x = (1 / (t + 273.15) - a) / (1 / (f[2] + 273.15) - a);
    return 100 * f[1] * Math.exp(x * Math.log(101.325 / f[1])) / 101.325;
  }
  function px(t) { return X0 + (t + 40) / 100 * (X1 - X0); }
  function py(v) { return Y0 - (Math.log(v) / Math.LN10 + 1) / 3 * (Y0 - Y1); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 72%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '" ' + (extra || "") + ">" + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = 0;
      LIST.forEach(function (f) { if (share(f, v.t) >= f[3]) n++; });
      return { ethanol: share(LIST[3], v.t), times: share(LIST[3], v.t) / 3.3, n: n, say: n === 0 ? "none" : n < 5 ? "some" : "all" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], k;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="' + X0 + '" y="' + Y1 + '" width="' + (X1 - X0) + '" height="' + (py(1) - Y1).toFixed(1) + '" fill="#B3471B" fill-opacity="0.1"/>');
      [0.1, 1, 10, 100].forEach(function (g) {
        out.push('<line class="' + (g === 1 ? "axis" : "grid") + '" x1="' + X0 + '" x2="' + X1 + '" y1="' + py(g).toFixed(1) + '" y2="' + py(g).toFixed(1) + '"/>');
        out.push(text("tick", X0 - 5, py(g) + 4, vi ? String(g).replace(".", ",") : g, "end"));
      });
      for (k = -40; k <= 60; k += 20) out.push(text("tick", px(k), Y0 + 15, k < 0 ? "\u2212" + -k : k));
      out.push(text("lab", (X0 + X1) / 2, Y0 + 34, vi ? "nhiệt độ của chất lỏng và không khí, °C" : "temperature of the liquid and the air, °C"));
      out.push(text("lab", 4, 15, vi ? "hơi, tính bằng số lần giới hạn dưới" : "vapour, in multiples of the lower limit", "start"));
      LIST.forEach(function (f) {
        var d = "", q, h, on = share(f, v.t) >= f[3];
        for (q = -40; q <= 60; q += 1) { h = share(f, q) / f[3]; if (h >= 0.1 && h <= 100) d += (d ? "L" : "M") + px(q).toFixed(1) + " " + py(h).toFixed(1); }
        out.push('<path fill="none" stroke-width="' + (on ? 2.2 : 1.3) + '" ' + ink("stroke", f[5]) + ' d="' + d + '"/>');
        out.push('<circle fill="none" stroke-width="1.6" ' + ink("stroke", f[5]) + ' cx="' + px(f[4]).toFixed(1) + '" cy="' + py(1).toFixed(1) + '" r="4.5"/>');
        out.push(text("lab", X1 + 6, py(share(f, 60) / f[3]) + (f[0] === "hexane" ? -1 : f[0] === "ethyl acetate" ? 7 : 5), f[0], "start", ink("fill", f[5])));
      });
      out.push('<line stroke-width="2" ' + ink("stroke", MARK) + ' x1="' + px(v.t).toFixed(1) + '" x2="' + px(v.t).toFixed(1) + '" y1="' + Y1 + '" y2="' + Y0 + '"/>');
      LIST.forEach(function (f) {
        var h = share(f, v.t) / f[3];
        if (h >= 0.1 && h <= 100) out.push('<circle ' + ink("fill", f[5]) + ' cx="' + px(v.t).toFixed(1) + '" cy="' + py(h).toFixed(1) + '" r="4"/>');
      });
      return out.join("");
    },
  };
})());
