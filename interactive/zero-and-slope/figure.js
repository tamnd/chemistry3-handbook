/* A1, chapter 12: a stick that gets old, and a meter that still believes in its line of the first day; see figure.yaml.
   The still picture is figs/A1/a1-12-two-buffers-one-line.py. */
chbFigure("zero-and-slope", (function () {
  var W = 400, H = 260, L = 48, R = 386, T = 20, B = 214, S = 58.46, STICK = "#0F766E", SAMPLE = "#1D4ED8", BAD = "#BE123C";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function stroke(hex, w, dash, pts) { return '<path fill="none" stroke-width="' + w + '"' + (dash ? ' stroke-dasharray="6 4"' : "") + " " + ink("stroke", hex) + ' d="' + pts.map(function (p, i) { return (i ? "L" : "M") + p[0].toFixed(1) + " " + p[1].toFixed(1); }).join("") + '"/>'; }
  function dot(x, y, r, hex, open) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" ' + (open ? 'class="bg" stroke-width="1.8" ' + ink("stroke", hex) : ink("fill", hex)) + "/>"; }
  function X(p) { return L + (R - L) * (p - 2) / 10; }
  function Y(e) { return B - (B - T) * (e + 320) / 640; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = v.slope / 100, e = 5.4 + v.shift + S * k * (6.86 - v.ph), shown = v.again ? v.ph : 6.86 - (e - 5.4) / S;
      return { volts: e, shown: shown, error: shown - v.ph, factor: Math.pow(10, v.ph - shown),
        say: v.again ? "again" : v.shift === 0 && v.slope === 100 ? "right" : v.slope === 100 ? "zero" : v.shift === 0 ? "flat" : "both" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k = v.slope / 100, wrong = Math.abs(m.error) > 0.02;
      function now(p) { return 5.4 + v.shift + S * k * (6.86 - p); }
      function first(p) { return 5.4 + S * (6.86 - p); }
      function both(f) { return [[X(2), Y(f(2))], [X(12), Y(f(12))]]; }
      [-300, -200, -100, 0, 100, 200, 300].forEach(function (e) { out.push(line(e ? "grid" : "axis", L, Y(e), R, Y(e)), text("num", L - 6, Y(e) + 4, String(e).replace("-", "\u2212"), "end")); });
      [2, 4, 6, 8, 10, 12].forEach(function (p) { out.push(line("grid", X(p), T, X(p), B), text("num", X(p), B + 15, p)); });
      out.push(line("axis", L, T, L, B), text("lab", (L + R) / 2, H - 12, "pH"), text("lab", L - 6, 12, "mV", "end"));
      if (!v.again) out.push(stroke("#6B7280", 1.5, true, both(first)));
      out.push(stroke(STICK, 2.6, false, both(now)));
      [4.01, 6.86].forEach(function (p) { out.push(dot(X(p), Y(v.again ? now(p) : first(p)), 3.6, "#6B7280")); });
      if (wrong) out.push(stroke(BAD, 1.4, true, [[X(v.ph), Y(m.volts)], [X(m.shown), Y(m.volts)], [X(m.shown), B]]));
      out.push(stroke(SAMPLE, 1.2, true, [[X(v.ph), Y(m.volts)], [X(v.ph), B]]), dot(X(v.ph), Y(m.volts), 5, SAMPLE));
      if (wrong) out.push(dot(X(m.shown), Y(m.volts), 5, BAD, true));
      out.push(text("lab", R - 4, T + 12, vi ? "đường liền: điện cực hôm nay" : "solid line: the stick today", "end"));
      if (!v.again) out.push(text("lab", R - 4, T + 28, vi ? "đường đứt: điều máy đo tin" : "dashed line: what the meter believes", "end"));
      return out.join("");
    }
  };
})());
