/* Q2, chapter 1: a gap, the band of its error, and the share of the upper form at both ends of the band. See figure.yaml.
   The still twin is figs/Q2/q2-01-slide-the-error.py. */
chbFigure("slide-the-error", (function () {
  var W = 440, H = 214, RT = 2.479, GREEN = "#166534", BLUE = "#1D4ED8", RED = "#BE123C";
  function X(v) { return 24 + (v + 12) * 392 / 40; }
  function share(gap) { var w = Math.exp(-gap / RT); return 100 * w / (1 + w); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function say(v) { var low = v.gap - v.err; return low > 0 ? "sure" : low === 0 ? "edge" : "open"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { low: v.gap - v.err, least: share(v.gap + v.err), most: share(v.gap - v.err), say: say(v) }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", c = { sure: GREEN, edge: BLUE, open: RED }[m.say], k, a = v.gap - v.err, b = v.gap + v.err;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push('<path stroke="currentColor" fill="none" d="M' + X(-12) + " 62H" + X(28) + '"/>');
      for (k = -10; k <= 25; k += 5) {
        out.push('<path stroke="currentColor" d="M' + X(k).toFixed(1) + " 58v8" + '"/>');
        out.push(text("lab", X(k), 96, String(k).replace("-", "−")));
      }
      out.push("<rect " + ink("fill", c) + ' fill-opacity="0.35" x="' + X(a).toFixed(1) + '" y="46" width="' + Math.max(1, X(b) - X(a)).toFixed(1) + '" height="32"/>');
      out.push("<path " + ink("stroke", c) + ' stroke-width="3" d="M' + X(v.gap).toFixed(1) + ' 40v44"/>');
      out.push('<path stroke="currentColor" stroke-dasharray="4 3" d="M' + X(0).toFixed(1) + ' 26v58"/>');
      out.push(text("lab", X(0), 20, vi ? "bằng nhau" : "equal"));
      out.push(text("lab", X(8), 114, vi ? "khoảng cách, kJ/mol" : "gap, kJ/mol"));
      // the share of the upper form: a bar of 100 percent with its uncertain part
      out.push('<rect fill="none" stroke="currentColor" x="24" y="150" width="392" height="22"/>');
      out.push("<rect " + ink("fill", c) + ' fill-opacity="0.8" x="24" y="150" width="' + (3.92 * m.least).toFixed(1) + '" height="22"/>');
      out.push("<rect " + ink("fill", c) + ' fill-opacity="0.3" x="' + (24 + 3.92 * m.least).toFixed(1) + '" y="150" width="' + (3.92 * (m.most - m.least)).toFixed(1) + '" height="22"/>');
      out.push(text("lab", 24, 143, vi ? "phần của dạng trên: chắc chắn (đậm) và có thể (nhạt)" : "share of the upper form: certain (dark) and possible (light)", "start"));
      out.push(text("lab", 24, 188, "0 %", "start"));
      out.push(text("lab", 416, 188, "100 %", "end"));
      return out.join("");
    },
  };
})());
