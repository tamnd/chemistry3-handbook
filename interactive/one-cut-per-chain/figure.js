/* M1, chapter 14: both averages and the dispersity against the cuts for each chain. See figure.yaml. */
chbFigure("one-cut-per-chain", (function () {
  var W = 420, H = 250, BASE = 200, HIGH = 160, WIDE = 160, LEFT = 30, RIGHT = 246;
  var INKS = ["#1D4ED8", "#B45309", "#0F766E"], GREY = "#6B7280", DASH = ["6 3", "none", "2 2.5"];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function start(v) { return Math.max(1, Math.min(3, Math.round(v.d))); }
  function after(q, d) {
    if (q < 1e-9) return [1, d, d];
    var whole = d > 1 ? Math.pow(1 + q * (d - 1), -1 / (d - 1)) : Math.exp(-q), mn = 1 / (1 + q), mw = 2 * (whole - 1 + q) / (q * q);
    return [mn, mw, mw / mn];
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = start(v), a = after(v.q, d);
      return { mn: 100 * a[0], mw: 100 * a[1], width: a[2], say: v.q === 0 ? "none" : d === 1 ? "narrow" : d === 2 ? "flory" : "wide" };
    },
    draw: function (v, m, t) {
      var d = start(v), q = v.q, now = after(q, d), vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function text(x, y, words, where) { return '<text class="lab" text-anchor="' + (where || "middle") + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '">' + words + "</text>"; }
      function px(x0, x) { return x0 + WIDE * x / 10; }
      function py(y) { return BASE - HIGH * y / 3; }
      function curve(x0, d, k, hex, wide, dash, faint) {
        var p = [];
        for (var j = 0; j <= 100; j++) p.push(t.f2(px(x0, 0.1 * j)) + " " + t.f2(py(after(0.1 * j, d)[k])));
        return '<path class="line" d="M' + p.join(" L") + '" style="fill:none;stroke-dasharray:' + dash + ";stroke-width:" + wide + ";stroke-opacity:" + faint + (hex ? ";" + ink("stroke", hex) : "") + '"/>';
      }
      function dot(x0, y, hex) { return '<circle cx="' + t.f2(px(x0, q)) + '" cy="' + t.f2(py(y)) + '" r="4.5" style="stroke:none' + (hex ? ";" + ink("fill", hex) : ";fill:var(--ink, #1a1a1a)") + '"/>'; }
      [LEFT, RIGHT].forEach(function (x0) {
        [0, 1, 2, 3].forEach(function (y) {
          out.push('<line x1="' + x0 + '" y1="' + t.f2(py(y)) + '" x2="' + (x0 + WIDE) + '" y2="' + t.f2(py(y)) + '" style="stroke-width:' + (y ? 0.8 : 1.6) + ";stroke-opacity:" + (y ? 0.4 : 1) + ";" + ink("stroke", GREY) + '"/>', text(x0 - 6, py(y) + 5, String(y), "end"));
        });
        [0, 5, 10].forEach(function (x) { out.push(text(px(x0, x), BASE + 17, String(x))); });
        out.push(text(x0 + WIDE / 2, BASE + 38, vi ? "số lần cắt cho mỗi mạch" : "cuts for each chain"));
      });
      out.push(text(LEFT, 24, vi ? "trung bình; theo số lúc đầu = 1" : "averages, first number = 1", "start"), text(RIGHT, 24, "Đ", "start"));
      out.push(curve(LEFT, d, 0, "", 2, "none", 1), curve(LEFT, d, 1, INKS[d - 1], 2, "none", 1));
      [1, 2, 3].forEach(function (k) { out.push(curve(RIGHT, k, 2, INKS[k - 1], k === d ? 2.4 : 1.2, DASH[k - 1], k === d ? 1 : 0.6)); });
      out.push(dot(LEFT, now[1], INKS[d - 1]), dot(LEFT, now[0], ""), dot(RIGHT, now[2], INKS[d - 1]));
      out.push(text(188, 60, vi ? "trên: theo khối lượng" : "above: mass average", "end"), text(188, 78, vi ? "dưới: theo số mạch" : "below: number average", "end"));
      return out.join("");
    }
  };
})());
