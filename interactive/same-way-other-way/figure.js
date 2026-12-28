/* P9, chapter 11: the two ends of a chain turn the same way or against each other; see figure.yaml. */
chbFigure("same-way-other-way", (function () {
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

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = v.turn === 0 ? 0 : v.turn === 90 ? 1 : Math.sin(v.turn * PI / 180), same = v.way === 1;
      return { left: 100 * s, right: (same && s ? -100 : 100) * s, say: v.turn === 0 ? "flat" : v.turn === 90 ? (same ? "trans" : "cis") : same ? "split" : "together" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", same = v.way === 1, gap = 82 - 30 * v.turn / 90, y = 140, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, x;
      out += line([20, y], [440, y], 1, GREY, ' stroke-dasharray="4 4"');
      out += text(230, 24, same ? (vi ? "cùng chiều" : "the same way") : (vi ? "ngược chiều nhau" : "against each other"));
      for (k = 0; k < 2; k += 1) {
        x = 230 + (k ? gap : -gap);
        out += end(x, y, k === 0, k && !same ? -v.turn : v.turn, "#9CA3AF", "#9CA3AF", 46, false);
        out += curl(230 + (k ? 82 : -82), y, 78, k === 0 || same, GREEN);
      }
      out += disc([30, 236], 6, true) + text(44, 240, vi ? "nhóm phía ngoài" : "outer group", "start") + disc([250, 236], 6, false) + text(264, 240, vi ? "nhóm phía trong" : "inner group", "start");
      out += text(20, 132, vi ? "mặt phẳng" : "plane", "start");
      return out;
    },
  };
})());
