/* I1, chapter 11: a band of the shape of a bell curve over the energy, and the colour of a bulb behind it; see figure.yaml. The same model
   as in figs/I1/i1-11-colours-and-gaps.py: the matching curves of the eye are sums of bell curves. */
chbFigure("gap-slider", (function () {

  var W = 460, H = 210, HC = 1239.84, WIDE = 0.36, X0 = 24, X1 = 322, BASE = 156;
  var TO = [[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]], WHITE = [0.9505, 1.0, 1.089];
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function lobe(w, mid, left, right) { return Math.exp(-0.5 * Math.pow((w - mid) * (w < mid ? left : right), 2)); }
  function eye(w) {
    return [1.056 * lobe(w, 599.8, 0.0264, 0.0323) + 0.362 * lobe(w, 442.0, 0.0624, 0.0374) - 0.065 * lobe(w, 501.1, 0.0490, 0.0382),
      0.821 * lobe(w, 568.8, 0.0213, 0.0247) + 0.286 * lobe(w, 530.9, 0.0613, 0.0322), 1.217 * lobe(w, 437.0, 0.0845, 0.0278) + 0.681 * lobe(w, 459.0, 0.0385, 0.0725)];
  }
  function rgb(xyz) { return TO.map(function (r) { return r[0] * xyz[0] + r[1] * xyz[1] + r[2] * xyz[2]; }); }
  function take(w, v) { return v.much * Math.exp(-0.5 * Math.pow((HC / w - v.gap) / WIDE, 2)); }
  // the colour of white light that went through the bulb, as red, green and blue from 0 to 255
  function seen(v) {
    var sum = [0, 0, 0], all = [0, 0, 0], w;
    for (w = 380; w <= 780; w += 5) {
      eye(w).forEach(function (e, k) { sum[k] += e * Math.pow(10, -take(w, v)); all[k] += e; });
    }
    return rgb(sum.map(function (s, k) { return s / all[k] * WHITE[k]; })).map(function (u) {
      u = Math.min(1, Math.max(0, u));
      return Math.round(255 * (u <= 0.0031308 ? 12.92 * u : 1.055 * Math.pow(u, 1 / 2.4) - 0.055));
    });
  }
  // the light of one wavelength, for the strip
  function rainbow(w) {
    var c = rgb(eye(Math.min(640, Math.max(432, w)))), low = Math.min(0, c[0], c[1], c[2]), top;
    c = c.map(function (u) { return u - low; });
    top = Math.max(c[0], c[1], c[2]);
    return "rgb(" + c.map(function (u) { return Math.round(255 * Math.pow(u / top * Math.min(1, 0.25 + 0.75 * Math.min((w - 375) / 45, (725 - w) / 60, 1)), 0.6)); }).join(",") + ")";
  }
  function name(c) {
    var top = Math.max(c[0], c[1], c[2]), d = top - Math.min(c[0], c[1], c[2]), h;
    if (d < 38) return top > 200 ? "none" : "dark";
    if (top < 110) return "dark";
    h = top === c[0] ? 60 * (c[1] - c[2]) / d : top === c[1] ? 120 + 60 * (c[2] - c[0]) / d : 240 + 60 * (c[0] - c[1]) / d;
    return h >= 40 && h < 80 ? "yellow" : h < 40 && h > -25 ? "red" : h >= 80 && h < 235 ? "blue" : "violet";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = 0, s = 0, w;
      for (w = 400; w <= 700; w += 5) { s += 1 - Math.pow(10, -take(w, v)); n += 1; }
      return { peak: HC / v.gap, lost: 100 * s / n, say: name(seen(v)) };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", c = seen(v), pts = [], w, cx = 396, cy = 96, r = 40;
      function X(q) { return X0 + (X1 - X0) * (q - 250) / 470; }
      function Y(a) { return BASE - 30 * a; }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (w = 380; w < 720; w += 4) out.push('<rect x="' + X(w).toFixed(2) + '" y="' + BASE + '" width="' + (X(w + 4) - X(w) + 0.2).toFixed(2) + '" height="11" fill="' + rainbow(w + 2) + '"/>');
      for (w = 250; w <= 720; w += 2) pts.push(X(w).toFixed(2) + "," + Y(take(w, v)).toFixed(2));
      out.push('<polygon points="' + X(250) + "," + BASE + " " + pts.join(" ") + " " + X(720) + "," + BASE + '" fill="#6B7280" fill-opacity="0.3"/>');
      out.push('<polyline class="line" points="' + pts.join(" ") + '"/>', line("axis", X0, BASE, X1, BASE));
      out.push(line("ref", X(m.peak), BASE, X(m.peak), Y(v.much)), text("lab", X(m.peak), Y(v.much) - 7, t.num(v.gap, 2) + " eV"));
      [300, 400, 500, 600, 700].forEach(function (q) { out.push(line("tick", X(q), BASE + 11, X(q), BASE + 15), text("num", X(q), BASE + 27, String(q))); });
      out.push(text("num", (X0 + X1) / 2, BASE + 42, vi ? "bước sóng (nm)" : "wavelength (nm)"), text("lab", X0, 16, vi ? "ánh sáng bị lấy đi" : "light that is taken", "start"));
      out.push('<path class="glass" style="fill:rgb(' + c.join(",") + ')" d="M' + (cx - 9) + " " + (cy - r + 1) + "v-20h18v20A" + r + " " + r + " 0 1 1 " + (cx - 9) + " " + (cy - r + 1) + 'Z"/>');
      out.push(text("lab", cx, 16, vi ? "phần còn lại" : "what stays"));
      return out.join("");
    },
  };
})());
