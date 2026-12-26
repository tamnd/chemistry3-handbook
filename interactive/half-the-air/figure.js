/* B2, chapter 6: the glucose for 60 ATP when a part of it is burned; see figure.yaml. */
chbFigure("half-the-air", (function () {
  var W = 460, H = 290, SUGAR = "#B45309", AIR = "#15803D", HOT = "#B91C1C", X0 = 46, X1 = 440, Y0 = 190, Y1 = 34, BURNED = 30, FERMENTED = 2, WORK = 60;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, hex) {
    return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function axis(x1, y1, x2, y2) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function X(p) { return X0 + p / 100 * (X1 - X0); }
  function Y(n) { return Y0 - n / 32 * (Y0 - Y1); }
  function each(p) { return (p * BURNED + (100 - p) * FERMENTED) / 100; }
  function bar(x, w, hex) { return w <= 0 ? "" : '<rect x="' + x.toFixed(1) + '" y="252" width="' + w.toFixed(1) + '" height="14" ' + ink("fill", hex) + "/>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = each(v.share), n = WORK / e, b = n * v.share / 100;
      return { each: e, need: n, burned: b, rest: n - b, say: v.share === 0 ? "none" : n > 15 ? "less" : "flat" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, pts = [], w = (X1 - X0) / 30;
      for (k = 0; k <= 100; k += 20) out += axis(X(k), Y0, X(k), Y0 + 4) + text(X(k), Y0 + 18, k);
      for (k = 0; k <= 30; k += 10) out += axis(X0 - 4, Y(k), X0, Y(k)) + text(X0 - 8, Y(k) + 4, k, "end");
      out += axis(X0, Y0, X1, Y0) + axis(X0, Y0, X0, Y1);
      out += text(8, 18, vi ? "glucose cho 60 ATP" : "glucose for 60 ATP", "start") + text((X0 + X1) / 2, Y0 + 38, vi ? "phần glucose được đốt, %" : "share of the glucose that is burned, %");
      for (k = 0; k <= 200; k++) pts.push(X(k * k / 400).toFixed(1) + "," + Y(WORK / each(k * k / 400)).toFixed(1));
      out += '<polyline points="' + pts.join(" ") + '" fill="none" stroke-width="2.4" ' + ink("stroke", SUGAR) + "/>";
      out += '<circle cx="' + X(v.share).toFixed(1) + '" cy="' + Y(m.need).toFixed(1) + '" r="5" ' + ink("fill", SUGAR) + "/>";
      out += bar(X0, m.burned * w, AIR) + bar(X0 + m.burned * w, m.rest * w, HOT);
      out += '<rect x="' + X0 + '" y="252" width="' + (X1 - X0) + '" height="14" fill="none" stroke-width="1" ' + ink("stroke", "#6B7280") + "/>";
      out += text(X0, 282, vi ? "đốt" : "burned", "start", AIR) + text(X0 + 60, 282, vi ? "lên men" : "fermented", "start", HOT);
      return out + text(X1, 282, vi ? "cả khung: 30 glucose" : "the whole frame: 30 glucose", "end");
    },
  };
})());
