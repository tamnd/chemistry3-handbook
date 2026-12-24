/* T1, chapter 8: one to four pans in a row, and the fresh steam that they need for the same syrup; see figure.yaml. */
chbFigure("enf-one-pan-or-two", (function () {
  var W = 460, H = 280, RED = "#B91C1C", INK = "#465B73", CP = 3.8, F = 1000, OFF = 769.2, FRESH = 2202.1, KG = 0.12, MID = 92;
  var LATENT = { 100: 2256.5, 85: 2295.4, 80: 2308.1, 70: 2333.1, 60: 2357.7, 55: 2369.9 };
  var ROWS = { 1: [100], 2: [100, 60], 3: [100, 80, 60], 4: [100, 85, 70, 55] };
  function chain(ts, first) {
    var out = [first], sum = first;
    for (var i = 1; i < ts.length; i += 1) {
      var m = (LATENT[ts[i - 1]] * out[i - 1] + CP * (ts[i - 1] - ts[i]) * (F - sum)) / LATENT[ts[i]];
      out.push(m); sum += m;
    }
    return { each: out, sum: sum };
  }
  function pans(n) {                                   /* the sum grows evenly with the first pan, so two tries are enough */
    var ts = ROWS[n], a = chain(ts, 0).sum, b = chain(ts, 100).sum, each = chain(ts, 100 * (OFF - a) / (b - a)).each;
    return { ts: ts, each: each, fresh: (F * CP * 20 + each[0] * LATENT[100]) / FRESH };
  }
  function text(x, y, s, side, colour) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (colour ? ";fill:" + colour : "") + '">' + s + "</text>"; }
  function band(x0, x1, kg, opacity) { return '<rect x="' + x0.toFixed(1) + '" y="' + (MID - KG * kg / 2).toFixed(1) + '" width="' + (x1 - x0).toFixed(1) + '" height="' + (KG * kg).toFixed(1) + '" fill="' + RED + '" fill-opacity="' + opacity + '"/>'; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = pans(v.pans);
      return { fresh: p.fresh, ratio: p.fresh / OFF, saved: v.pans === 1 ? 0 : pans(v.pans - 1).fresh - p.fresh, say: ["", "one", "two", "three", "four"][v.pans] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', p = pans(v.pans), n = v.pans, w = 44, X0 = 66, gap = (W - 2 * X0 - n * w) / (n + 1), x = X0;
      function kg(a) { return a.toFixed(0) + " kg"; }
      if (n < 3) gap = 70;
      out += text(8, 18, vi ? "hơi mới" : "fresh steam", "start", RED) + text(8, 34, kg(p.fresh), "start", RED);
      out += band(8, X0 + gap - 6, p.fresh, 0.5);
      x = X0 + gap - 6;
      p.ts.forEach(function (a, i) {
        out += '<rect x="' + x.toFixed(1) + '" y="42" width="' + w + '" height="100" fill="none" stroke="' + INK + '" stroke-width="1.8"/>' + text(x + w / 2, MID + 4, a + " °C");
        var last = i === n - 1, end = last ? Math.min(x + w + gap + 30, W - 8) : x + w + gap;
        out += band(x + w, end, p.each[i], last ? 0.18 : 0.35) + text((x + w + end) / 2, 158, kg(p.each[i]));
        x = end;
      });
      out += text(8, 188, vi ? "hơi mới cho cùng lượng xi-rô, kg" : "fresh steam for the same syrup, kg", "start");
      [1, 2, 3, 4].forEach(function (k) {
        var f = pans(k).fresh, y = 192 + 20 * (k - 1), on = k === n;
        out += text(20, y + 14, String(k), "middle", on ? RED : "") + '<rect x="32" y="' + (y + 3) + '" width="' + (0.42 * f).toFixed(1) + '" height="14" fill="' + (on ? RED : INK) + '" fill-opacity="' + (on ? 0.6 : 0.25) + '"/>' + text(38 + 0.42 * f, y + 14, f.toFixed(0), "start", on ? RED : "");
      });
      return out;
    },
  };
})());
