/* P9, chapter 11: a chain with two methyl groups closes in one of two ways; see figure.yaml. */
chbFigure("marked-ends", (function () {
  var W = 460, H = 270, PI = Math.PI, GREY = "#6B7280", GREEN = "#15803D", PLUS = "#1D4ED8", MINUS = "#B45309", RED = "#B91C1C", BLACK = "#1F2328";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, extra) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(a, b, width, hex, extra) {
    return '<line x1="' + a[0].toFixed(2) + '" y1="' + a[1].toFixed(2) + '" x2="' + b[0].toFixed(2) + '" y2="' + b[1].toFixed(2) + '" stroke-width="' + width + '" ' + ink("stroke", hex) + (extra || "") + "/>";
  }
  function disc(p, r, black) {
    return '<circle cx="' + p[0].toFixed(2) + '" cy="' + p[1].toFixed(2) + '" r="' + r + '" stroke-width="1.5" stroke="' + BLACK + '" fill="' + (black ? BLACK : "#FFFFFF") + '" style="stroke:var(--ink, #1F2328);fill:' + (black ? "var(--ink, #1F2328)" : "var(--paper, #FFFFFF)") + '"/>';
  }
  function put(x, y, u, w, turn) {        /* the point (u, w), w upwards, after a turn like the hands of a clock */
    var a = turn * PI / 180;
    return [x + u * Math.cos(a) + w * Math.sin(a), y - (w * Math.cos(a) - u * Math.sin(a))];
  }
  function lobe(x, y, turn, long, hex) {
    var d = "", k, s, p;
    for (k = 0; k < 40; k += 1) {
      s = 2 * PI * k / 40;
      p = put(x, y, 0.45 * long * Math.sin(s) * Math.sqrt((1 - Math.cos(s)) / 2), long * (1 - Math.cos(s)) / 2, turn);
      d += (k ? "L" : "M") + p[0].toFixed(2) + " " + p[1].toFixed(2);
    }
    return '<path d="' + d + 'Z" fill-opacity="0.45" stroke-width="1.2" fill="' + hex + '" ' + ink("stroke", hex) + "/>";
  }
  function end(x, y, left, turn, up, down, long, inside) {  /* one end from the front; the black mark is the outer group, or the inner one if `inside` */
    var s = left ? -1 : 1, arm = long * 1.02, a = put(x, y, s * arm, 0, turn), b = put(x, y, -s * arm, 0, turn);
    return line(a, b, 2, BLACK) + lobe(x, y, turn, long, up) + lobe(x, y, turn + 180, long, down) + disc(a, 6, !inside) + disc(b, 6, !!inside) + disc([x, y], 2.5, true);
  }
  function curl(x, y, r, clock, hex) {    /* an arrow round (x, y) over the top */
    var d = "", k, a, p, q, n = 24;
    for (k = 0; k <= n; k += 1) {
      a = (clock ? -50 + 100 * k / n : 50 - 100 * k / n) * PI / 180;
      p = [x + r * Math.sin(a), y - r * Math.cos(a)];
      d += (k ? "L" : "M") + p[0].toFixed(2) + " " + p[1].toFixed(2);
    }
    a = (clock ? 50 : -50) * PI / 180;
    q = clock ? 1 : -1;
    d += "M" + (p[0] - q * 9 * Math.cos(a - q * 0.45)).toFixed(2) + " " + (p[1] - q * 9 * Math.sin(a - q * 0.45)).toFixed(2) + "L" + p[0].toFixed(2) + " " + p[1].toFixed(2);
    d += "L" + (p[0] - q * 9 * Math.cos(a + q * 0.55)).toFixed(2) + " " + (p[1] - q * 9 * Math.sin(a + q * 0.55)).toFixed(2);
    return '<path fill="none" stroke-width="2" d="' + d + '" ' + ink("stroke", hex) + "/>";
  }
  function polar(p, r, a) { return [p[0] + r * Math.cos(a * PI / 180), p[1] - r * Math.sin(a * PI / 180)]; }
  function second(a, b, side) {           /* the second line of a double bond */
    var l = Math.hypot(b[0] - a[0], b[1] - a[1]), n = [-(b[1] - a[1]) / l * 6 * side, (b[0] - a[0]) / l * 6 * side], d = [(b[0] - a[0]) * 0.12, (b[1] - a[1]) * 0.12];
    return line([a[0] + n[0] + d[0], a[1] + n[1] + d[1]], [b[0] + n[0] - d[0], b[1] + n[1] - d[1]], 2.2, BLACK);
  }
  function wedge(a, b, front) {
    var l = Math.hypot(b[0] - a[0], b[1] - a[1]), u = [(b[0] - a[0]) / l, (b[1] - a[1]) / l], out = "", k, s, h;
    if (front) {
      return '<path d="M' + a[0].toFixed(1) + " " + a[1].toFixed(1) + "L" + (b[0] - 5 * u[1]).toFixed(1) + " " + (b[1] + 5 * u[0]).toFixed(1) + "L" + (b[0] + 5 * u[1]).toFixed(1) + " " + (b[1] - 5 * u[0]).toFixed(1) + 'Z" fill="' + BLACK + '" style="fill:var(--ink, #1F2328)"/>';
    }
    for (k = 1; k < 7; k += 1) {
      s = k / 7;
      h = 5 * s;
      out += line([a[0] + s * l * u[0] - h * u[1], a[1] + s * l * u[1] + h * u[0]], [a[0] + s * l * u[0] + h * u[1], a[1] + s * l * u[1] - h * u[0]], 1.6, BLACK);
    }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = v.way === 1 ? 1 : -1, left = v.chain < 3 ? 1 : -1, right = v.chain === 1 ? -s : s;
      return { left: left, right: right, say: (v.way === 1 ? "same-" : "against-") + (left === right ? "cis" : "trans") };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", y = 122, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', b, c, a, d, q, k, inside;
      b = [44, y - 19]; c = [44, y + 19]; a = polar(b, 38, 30); d = polar(c, 38, -30);
      out += line(b, c, 2.4, BLACK) + line(b, a, 2.4, BLACK) + line(c, d, 2.4, BLACK) + second(b, a, 1) + second(c, d, -1);
      for (k = 0; k < 2; k += 1) {
        inside = k ? v.chain > 1 : v.chain > 2;
        q = polar(k ? d : a, 26, k ? (inside ? 30 : -90) : (inside ? -30 : 90));
        out += line(k ? d : a, q, 2.4, BLACK) + disc(q, 6.5, true);
      }
      out += line([128, y], [148, y], 2, GREEN) + line([142, y - 5], [148, y], 2, GREEN) + line([142, y + 5], [148, y], 2, GREEN);
      out += end(200, y, true, 90, "#9CA3AF", "#9CA3AF", 31, v.chain > 2) + end(268, y, false, v.way === 1 ? 90 : -90, "#9CA3AF", "#9CA3AF", 31, v.chain > 1);
      out += curl(200, y, 48, true, GREEN) + curl(268, y, 48, v.way === 1, GREEN);
      out += line([320, y], [340, y], 2, GREY) + line([334, y - 5], [340, y], 2, GREY) + line([334, y + 5], [340, y], 2, GREY);
      a = [360, y - 22]; b = [360, y + 22]; c = [404, y + 22]; d = [404, y - 22];
      out += line(a, b, 2.4, BLACK) + second(a, b, -1) + line(b, c, 2.4, BLACK) + line(c, d, 2.4, BLACK) + line(d, a, 2.4, BLACK);
      q = polar(d, 28, 40); out += wedge(d, q, m.left > 0) + disc(polar(d, 33, 40), 6.5, true);
      q = polar(c, 28, -40); out += wedge(c, q, m.right > 0) + disc(polar(c, 33, -40), 6.5, true);
      out += text(70, 226, v.chain === 1 ? "(2E,4E)" : v.chain === 2 ? "(2E,4Z)" : "(2Z,4Z)") + text(234, 226, v.way === 1 ? (vi ? "cùng chiều" : "the same way") : (vi ? "ngược chiều nhau" : "against each other")) + text(388, 226, m.left === m.right ? "cis" : "trans");
      out += text(70, 26, vi ? "mạch" : "the chain") + text(234, 26, vi ? "hai đầu, nhìn từ phía trước" : "the ends from the front") + text(388, 26, vi ? "vòng" : "the ring");
      return out;
    },
  };
})());
