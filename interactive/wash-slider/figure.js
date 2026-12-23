/* A1, chapter 2: 60 mL of water in one to six equal portions go through a bed of sand that holds r mL. What is left of the salt is
   r/v (r/(r + v))^(n - 1) with v = 60/n, as in figs/A1/a1-02-wash-slider.py. The colour of the bed has the scale of that picture. */
chbFigure("wash-slider", (function () {
  var W = 420, H = 232, ALL = 60, BLUE = "#1D4ED8", X0 = 262, Y0 = 186, DX = 25;
  function text(c, x, y, s, anchor, more) {
    return '<text class="' + c + '"' + (more || "") + ' x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function rect(x, y, w, h, more) {
    return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" ' + more + "/>";
  }

  function left(n, r) { var v = ALL / n; return 100 * r / v * Math.pow(r / (r + v), n - 1); }
  function dice(k) { var s = Math.sin(k * 127.1 + 11.7) * 43758.5453; return s - Math.floor(s); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var now = left(v.n, v.r), before = v.n > 1 ? left(v.n - 1, v.r) : 100;
      return { each: ALL / v.n, share: now, say: v.n === 1 ? "one" : before - now > 1 ? "worth" : "little" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [rect(0, 0, W, H, 'class="bg"')], i, j, x, y, k = 0, top = 1, p;
      // the portions, each in its glass
      for (i = 0; i < v.n; i++) {
        x = 18 + 33 * i;
        out.push(rect(x, 50 - m.each * 0.55, 24, m.each * 0.55, 'fill="' + BLUE + '" fill-opacity="0.12"'));
        out.push('<path class="glass" d="M' + x + " 13L" + x + " 50L" + (x + 24) + " 50L" + (x + 24) + ' 13"/>');
      }
      out.push(text("lab", 18, 68, v.n + " × " + String(Math.round(10 * m.each) / 10) + " mL", "start"));
      // the bed: water with what is left of the salt, and the grains
      out.push(rect(18, 82, 200, 126, 'fill="' + BLUE + '" fill-opacity="' + t.f2(0.05 + 0.5 * Math.min(1, m.share / 15)) + '"'));
      for (j = 0; j < 8; j++) {
        for (i = 0; i < 12; i++) {
          x = 28 + 16.1 * i + (j % 2 ? 8 : 0); y = 92.5 + 15 * j; k++;
          if (x > 210) continue;
          out.push('<circle cx="' + t.f2(x + 0.9 * dice(k) - 0.4) + '" cy="' + t.f2(y + 0.9 * dice(k + 300) - 0.4) + '" r="' + t.f2(6.7 + 0.9 * dice(k + 600)) + '" fill="#E7D3A8" stroke="#A98B52" stroke-width="0.7"/>');
        }
      }
      out.push(rect(18, 82, 200, 126, 'class="box"'));
      // what is left for one to six portions
      for (i = 1; i <= 6; i++) top = Math.max(top, left(i, v.r));
      out.push(text("lab", X0 - 8, 20, vi ? "muối còn lại, %" : "salt that is left, %", "start"));
      for (i = 1; i <= 6; i++) {
        p = left(i, v.r); y = 134 * p / top; x = X0 + DX * (i - 1);
        out.push(rect(x, Y0 - y, 17, y, 'fill="' + BLUE + '" fill-opacity="' + (i === v.n ? "0.85" : "0.2") + '"'));
        if (i === v.n) out.push(text("num", x + 8.5, Y0 - y - 5, p.toFixed(1)));
        out.push(text("num", x + 8.5, Y0 + 14, String(i)));
      }
      out.push('<path class="axis" d="M' + (X0 - 8) + " " + Y0 + "L" + (X0 + 6 * DX - 2) + " " + Y0 + '"/>');
      out.push(text("lab", X0 + 3 * DX - 4, Y0 + 32, vi ? "số phần nước" : "number of portions"));
      return out.join("");
    },
  };
})());
