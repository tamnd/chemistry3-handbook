/* B2, chapter 6: the stock of empty trays in an invented muscle; see figure.yaml. */
chbFigure("trays-run-out", (function () {
  var W = 460, H = 270, LINE = "#6D28D9", STOP = "#B91C1C", X0 = 50, X1 = 440, Y0 = 215, Y1 = 40, STOCK = 0.5;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, hex) {
    return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function axis(x1, y1, x2, y2) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function X(s) { return X0 + s / 3 * (X1 - X0); }
  function Y(c) { return Y0 - c / 0.6 * (Y0 - Y1); }
  // Two trays are loaded for each glucose, and the share that comes back is not lost.
  function state(back, time) {
    var loss = 2 * (100 - back) / 100, end = loss > 0 ? STOCK / loss : Infinity, ran = Math.min(time, end);
    return { empty: time >= end - 1e-9 ? 0 : STOCK - loss * time, ran: ran, end: end };
  }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = state(v.back, v.time);
      return { empty: s.empty, sugar: s.ran, atp: 2 * s.ran, say: s.end === Infinity ? "level" : s.empty > 0 ? "falls" : "stop" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, end = state(v.back, 0).end, last = Math.min(3, end);
      for (k = 0; k <= 6; k++) out += axis(X(k / 2), Y0, X(k / 2), Y0 + 4) + text(X(k / 2), Y0 + 18, k / 2);
      for (k = 0; k <= 5; k++) out += axis(X0 - 4, Y(k / 10), X0, Y(k / 10)) + text(X0 - 8, Y(k / 10) + 4, k ? "0." + k : "0", "end");
      out += axis(X0, Y0, X1, Y0) + axis(X0, Y0, X0, Y1);
      out += text(8, 18, vi ? "khay rỗng, mmol/kg" : "empty trays, mmol/kg", "start") + text((X0 + X1) / 2, Y0 + 40, vi ? "thời gian, s" : "time, s");
      out += '<line x1="' + X(0) + '" y1="' + Y(STOCK).toFixed(1) + '" x2="' + X(last).toFixed(1) + '" y2="' + Y(end === Infinity ? STOCK : Math.max(0, STOCK * (1 - last / end))).toFixed(1) + '" stroke-width="2.6" ' + ink("stroke", LINE) + "/>";
      if (end < 3) {
        out += '<line x1="' + X(end).toFixed(1) + '" y1="' + Y0 + '" x2="' + X(3) + '" y2="' + Y0 + '" stroke-width="3" ' + ink("stroke", STOP) + "/>";
        out += text(X1, 18, (vi ? "dừng sau " : "stops after ") + end.toFixed(2) + " s", "end", STOP);
      }
      out += '<line x1="' + X(v.time).toFixed(1) + '" y1="' + Y0 + '" x2="' + X(v.time).toFixed(1) + '" y2="' + Y1 + '" stroke-width="1" ' + ink("stroke", "#6B7280") + "/>";
      return decimals(out + '<circle cx="' + X(v.time).toFixed(1) + '" cy="' + Y(m.empty).toFixed(1) + '" r="5" ' + ink("fill", m.empty > 0 ? LINE : STOP) + "/>", t);
    },
  };
})());
