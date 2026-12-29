/* E4, chapter 4: the lever on the melting map of diopside and anorthite; see figure.yaml. */
chbFigure("lever-on-a-line", (function () {
  var W = 460, H = 270, R = 8.314462618, DI = { h: 137700, t: 1668, m: 216.550 }, AN = { h: 133000, t: 1830, m: 278.207 };
  var LOW = { t: 1609.65807945 - 273.15, w: 35.7523525648 }, PX = "#7A4A24", PL = "#4F86C6", ME = "#C4570C";
  function text(c, x, y, s, anchor, hex) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (hex ? ' style="fill:' + hex + '"' : "") + ">" + s + "</text>"; }
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function line(a, b, c, d, hex, wide, dash) {
    return '<path d="M' + a.toFixed(1) + " " + b.toFixed(1) + "L" + c.toFixed(1) + " " + d.toFixed(1) + '" style="fill:none;stroke:' + hex + ";stroke-width:" + (wide || 1) + (dash ? ";stroke-dasharray:5 4" : "") + '"/>';
  }
  function curve(points, hex, wide, dash) {
    return '<path d="M' + points.map(function (p) { return p[0].toFixed(1) + " " + p[1].toFixed(1); }).join("L") + '" style="fill:none;stroke:' + hex + ";stroke-width:" + wide + (dash ? ";stroke-dasharray:5 4" : "") + '"/>';
  }
  function part(s, c) { return Math.exp(-s.h / R * (1 / (c + 273.15) - 1 / s.t)); }
  function mass(x) { return 100 * x * AN.m / (x * AN.m + (1 - x) * DI.m); }
  function besideDi(c) { return mass(1 - part(DI, c)); }
  function besideAn(c) { return mass(part(AN, c)); }
  function end(w) { // the temperature at which the last crystal goes
    var a = w / AN.m, x = a / (a + (100 - w) / DI.m), s = w < LOW.w ? DI : AN;
    return 1 / (1 / s.t - R * Math.log(w < LOW.w ? 1 - x : x) / s.h) - 273.15;
  }
  function px(w) { return 46 + 3.05 * w; }
  function py(c) { return 228 - 0.7 * (c - 1290); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = v.temperature, r = v.rock, w;
      if (c < LOW.t) return { share: 0, melt: 0, say: "solid" };
      if (c >= end(r)) return { share: 1, melt: r, say: "liquid" };
      if (r < LOW.w) { w = besideDi(c); return { share: r / w, melt: w, say: "diopside" }; }
      w = besideAn(c);
      return { share: (100 - r) / (100 - w), melt: w, say: "anorthite" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', a = [], b = [], i, w, y = py(v.temperature), x = px(v.rock);
      for (i = 0; i <= 40; i++) { w = LOW.w * i / 40; a.push([px(w), py(end(w))]); w = LOW.w + (100 - LOW.w) * i / 40; b.push([px(w), py(end(w))]); }
      for (i = 1300; i <= 1550; i += 50) out += line(px(0), py(i), px(100), py(i), "var(--rule, #9aa3af)", 0.5) + text("num", px(0) - 9, py(i) + 4, "" + i, "end");
      for (i = 0; i <= 100; i += 20) out += line(px(i), 228, px(i), 232, "var(--ink, #1a1a1a)", 1) + text("num", px(i), 243, "" + i);
      out += line(px(0), 32, px(0), 228, "var(--ink, #1a1a1a)", 1.2) + line(px(0), 228, px(100), 228, "var(--ink, #1a1a1a)", 1.2);
      out += line(px(0), py(LOW.t), px(100), py(LOW.t), "var(--ink, #1a1a1a)", 1.6) + curve(a, ink(PX), 2.6) + curve(b, ink(PL), 2.6);
      out += line(x, 30, x, 228, "var(--ink, #1a1a1a)", 1, true);
      out += text("lab", 6, 16, "°C", "start") + text("lab", x, 25, vi ? "đá" : "rock");
      out += text("lab", px(0) - 6, 260, "diopside", "start") + text("lab", px(50), 260, vi ? "phần trăm khối lượng anorthite" : "percent of anorthite by mass") + text("lab", px(100) + 10, 260, "anorthite", "end");
      // the lever
      if (m.say === "diopside" || m.say === "anorthite") {
        var s = m.say === "diopside" ? px(0) : px(100), q = px(m.melt), hex = m.say === "diopside" ? PX : PL;
        out += line(s, y, x, y, ink(ME), 6) + line(x, y, q, y, ink(hex), 6);
        out += '<circle cx="' + s.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="6" style="fill:' + ink(hex) + '"/><circle cx="' + q.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="6" style="fill:' + ink(ME) + '"/>';
        out += '<path d="M' + x.toFixed(1) + " " + (y + 3).toFixed(1) + "l-8 14h16z" + '" style="fill:var(--rule, #9aa3af);stroke:var(--ink, #1a1a1a);stroke-width:1.2"/>';
      } else {
        out += '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="6" style="fill:' + (m.say === "liquid" ? ink(ME) : "var(--rule, #9aa3af)") + ';stroke:var(--ink, #1a1a1a);stroke-width:1.5"/>';
      }
      // right: how much of the rock is melt
      var top = 60, high = 150, f = m.share, X = 384, solid = m.say === "anorthite" ? PL : m.say === "diopside" ? PX : "#7C7F86";
      out += '<rect x="' + X + '" y="' + top + '" width="36" height="' + (high * (1 - f)).toFixed(1) + '" style="fill:' + ink(solid) + ';fill-opacity:.55"/>';
      out += '<rect x="' + X + '" y="' + (top + high * (1 - f)).toFixed(1) + '" width="36" height="' + (high * f).toFixed(1) + '" style="fill:' + ink(ME) + ';fill-opacity:.8"/>';
      out += '<rect x="' + X + '" y="' + top + '" width="36" height="' + high + '" style="fill:none;stroke:var(--ink, #1a1a1a);stroke-width:1.2"/>';
      out += text("lab", X + 18, top - 8, vi ? "tinh thể" : "crystals") + text("lab", X + 18, top + high + 16, f > 0 ? (vi ? "nóng chảy" : "melt") : (vi ? "chưa nóng chảy" : "no melt"));
      return out + text("num", X + 41, Math.min(top + high - 2, Math.max(top + 10, top + high * (1 - f) + 4)), vi ? f.toFixed(2).replace(".", ",") : f.toFixed(2), "start");
    }
  };
})());
