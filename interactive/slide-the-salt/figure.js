/* B3, chapter 2: the melting of twenty pairs in salt from 0.01 to 1 mol/L; see figure.yaml. The still twin is figs/B3/b3-02-melting-and-salt.py. */
chbFigure("slide-the-salt", (function () {
  var W = 460, H = 276, R = 8.314462618, HEAT = 646000, LOW = 35, HIGH = 85, X0 = 46, X1 = 302, Y0 = 226, Y1 = 34, LINE = "#1E3A8A", MARK = "#C2410C", GREY = "#94A3B8";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, s, anchor) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function axis(x1, y1, x2, y2) { return '<line class="axis" x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '"/>'; }
  function line(x1, y1, x2, y2, hex, w, dash) {
    return '<line x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '" stroke-width="' + w + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + " " + ink("stroke", hex) + "/>";
  }
  function box(x, y, w, h, hex, o) {
    return '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(w) + '" height="' + f1(Math.max(h, 0)) + '" fill="' + hex + '" fill-opacity="' + o + '" stroke-width="1.3" ' + ink("stroke", hex) + "/>";
  }
  function tm(c) { return HEAT / (1741.4 - 4.184 * 0.368 * 19 * Math.log(c) - R * Math.log(1e-6 / 4)) - 273.15; }
  function open(t, mid) {
    var k = 2 * Math.exp(HEAT / R * (1 / (t + 273.15) - 1 / (mid + 273.15)));
    return 1 - (2 * k + 1 - Math.sqrt(4 * k + 1)) / (2 * k);
  }
  function X(t) { return X0 + (t - LOW) / (HIGH - LOW) * (X1 - X0); }
  function Y(s) { return Y0 - s * (Y0 - Y1); }
  function curve(mid, hex, w, dash) {
    var d = [];
    for (var i = 0; i <= 200; i++) { var c = LOW + i * (HIGH - LOW) / 200; d.push(f1(X(c)) + " " + Y(open(c, mid)).toFixed(2)); }
    return '<path fill="none" stroke-width="' + w + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + " " + ink("stroke", hex) + ' d="M' + d.join("L") + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = Math.pow(10, v.p);
      return { c: c, tm: tm(c), far: 0.304 / Math.sqrt(c), say: v.p < -1.5 ? "low" : v.p < -0.6 ? "cell" : v.p < -0.2 ? "sea" : "full" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, x, y;
      out += text(X0 - 34, 18, vi ? "phần đã mở, %" : "open, percent", "start");
      for (k = 0; k <= 4; k++) out += line(X0, Y(k / 4), X1, Y(k / 4), GREY, k ? 0.5 : 1.2) + text(X0 - 6, Y(k / 4) + 4, 25 * k, "end");
      for (k = 40; k <= 80; k += 10) out += line(X(k), Y0, X(k), Y0 + 5, GREY, 1.2) + text(X(k), Y0 + 19, k);
      out += text(X1, H - 12, vi ? "nhiệt độ, °C" : "temperature, °C", "end");
      out += curve(tm(0.01), GREY, 1.4, "4 4") + curve(tm(1), GREY, 1.4, "4 4") + curve(m.tm, LINE, 3);
      x = X(m.tm); y = Y(0.5);
      out += line(x, y, x, Y0, MARK, 1.4, "3 3") + '<circle cx="' + f1(x) + '" cy="' + f1(y) + '" r="5.5" stroke="#FFFFFF" stroke-width="1.5" fill="' + MARK + '"/>';
      /* the two lines of phosphates, 2 nm apart, and the reach of a charge, 20 pixels for a nanometre */
      var a = 340, b = 440, mid = 130, reach = 20 * m.far;
      [-1, 1].forEach(function (s) {
        var rim = mid + 20 * s, far = rim + s * reach;
        out += '<rect x="' + a + '" y="' + f1(Math.min(rim, far)) + '" width="' + (b - a) + '" height="' + f1(reach) + '" fill="' + MARK + '" fill-opacity="0.18"/>';
      });
      out += '<rect x="' + a + '" y="110" width="100" height="40" fill="' + LINE + '" fill-opacity="0.12"/>';
      [-1, 1].forEach(function (s) {
        var h = mid + 20 * s;
        out += line(a, h, b, h, LINE, 1.6);
        for (k = 0; k < 10; k++) out += '<circle cx="' + (a + 5 + 10 * k) + '" cy="' + h + '" r="4" stroke-width="1" fill="#FFFFFF" stroke="' + LINE + '"/><path d="M' + (a + 2.8 + 10 * k) + " " + h + 'h4.4" stroke-width="1" stroke="' + LINE + '"/>';
      });
      return out + text((a + b) / 2, 18, vi ? "điện tích với xa" : "a charge is felt") + text((a + b) / 2, 34, t.num(m.far, 1) + " nm") + line(a, 246, a + 20, 246, GREY, 2) + text(a + 27, 250, "1 nm", "start");
    },
  };
})());
