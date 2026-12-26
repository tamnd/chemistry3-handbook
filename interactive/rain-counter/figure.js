/* A3, chapter 2: the spread of a count and its share of the mean; see figure.yaml. */
chbFigure("rain-counter", (function () {
  var W = 460, H = 270, X0 = 24, X1 = 436, TOP = 108, LOW = 224, HIGH = 72, MOST = 1200, BLUE = "#1D4ED8", ORANGE = "#C2410C";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function chances(mean) {                                                                                 // the law of Poisson from 0 to twice the mean and more
    var logs = -mean, p = [], k, end = Math.ceil(mean + 8 * Math.sqrt(mean) + 10);
    for (k = 0; k <= end; k += 1) { if (k) logs += Math.log(mean / k); p.push(Math.exp(logs)); }
    return p;
  }
  function counts(k) { return X0 + (X1 - X0) * k / MOST; }
  function share(q) { return (X0 + X1) / 2 + (X1 - X0) / 2 * q; }                                          // q from -1 to 1

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = chances(v.mean), s = Math.sqrt(v.mean), sum = 0, k;
      for (k = 0; k < p.length; k += 1) if (Math.abs(k - v.mean) <= s) sum += p[k];
      return { spread: s, percent: 100 * s / v.mean, inside: 100 * sum, say: v.mean < 100 ? "wide" : "narrow" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', p = chances(v.mean), top = Math.max.apply(null, p), k, x, a, b, d, e, h, s = m.spread;
      out += '<rect fill-opacity="0.16" ' + ink("fill", ORANGE) + ' x="' + t.f2(counts(v.mean - s)) + '" y="' + (TOP - HIGH) + '" width="' + t.f2(counts(2 * s) - X0) + '" height="' + HIGH + '"/>';
      out += '<rect fill-opacity="0.16" ' + ink("fill", ORANGE) + ' x="' + t.f2(share(-s / v.mean)) + '" y="' + (LOW - HIGH) + '" width="' + t.f2(share(s / v.mean) - share(-s / v.mean)) + '" height="' + HIGH + '"/>';
      d = "M" + X0 + " " + TOP; e = "M" + t.f2(share(-1)) + " " + LOW;
      for (k = 0; k < p.length; k += 1) {
        h = HIGH * 0.94 * p[k] / top; a = counts(Math.max(k - 0.5, 0)); b = counts(k + 0.5);
        if (k + 0.5 <= MOST) d += "L" + t.f2(a) + " " + t.f2(TOP - h) + "L" + t.f2(b) + " " + t.f2(TOP - h);
        a = share(Math.max((k - 0.5) / v.mean, 0) - 1); b = share((k + 0.5) / v.mean - 1);
        if (b <= X1) e += "L" + t.f2(a) + " " + t.f2(LOW - h) + "L" + t.f2(b) + " " + t.f2(LOW - h); else if (a < X1) e += "L" + t.f2(a) + " " + t.f2(LOW - h) + "L" + X1 + " " + t.f2(LOW - h) + "L" + X1 + " " + LOW;
      }
      out += '<path stroke-width="1.6" fill-opacity="0.25" ' + 'fill="' + BLUE + '" stroke="' + BLUE + '" d="' + d + '"/><path stroke-width="1.6" fill-opacity="0.25" fill="' + BLUE + '" stroke="' + BLUE + '" d="' + e + '"/>';
      out += line("axis", X0, TOP, X1, TOP) + line("axis", X0, LOW, X1, LOW);
      for (k = 0; k <= MOST; k += 200) { x = counts(k); out += line("tick", x, TOP, x, TOP + 4) + text("num", x, TOP + 17, t.num(k, 0)); }
      for (k = -100; k <= 100; k += 50) { x = share(k / 100); out += line("tick", x, LOW, x, LOW + 4) + text("num", x, LOW + 17, (k > 0 ? "+" : "") + t.num(k, 0) + " %"); }
      out += text("num", X0, 22, vi ? "số đếm" : "the count", "start") + text("num", X0, 144, vi ? "lệch khỏi trung bình, phần trăm" : "away from the mean, percent", "start");
      return out + text("num", X1, 264, vi ? "dải màu cam: một độ lệch chuẩn về mỗi phía" : "orange band: one standard deviation to each side", "end");
    },
  };
})());
