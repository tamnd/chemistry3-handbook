/* I1, chapter 2: the sum over a cube of rock salt that grows, with its border ions cut or whole. See figure.yaml. */
chbFigure("grow-the-cube", (function () {
  var W = 440, H = 250, NA = "#B190FE", CL = "#5DB77D", MARK = "#0F6868", BAD = "#B3471B", M = 1.747565, seen = {};
  var X0 = 270, X1 = 426, TOP = 22, FOOT = 212, LOW = 1.2, HIGH = 2.3;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, at, cls) { return '<text class="' + (cls || "lab") + '" text-anchor="' + (at || "start") + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '">' + s + "</text>"; }
  function total(k, cut) {
    var key = k + "/" + cut;
    if (seen[key]) return seen[key];
    var s = 0, q = 0, x, y, z, w, c;
    for (x = -k; x <= k; x++) for (y = -k; y <= k; y++) for (z = -k; z <= k; z++) {
      w = cut ? (Math.abs(x) === k ? 0.5 : 1) * (Math.abs(y) === k ? 0.5 : 1) * (Math.abs(z) === k ? 0.5 : 1) : 1;
      c = (x + y + z) % 2 ? -1 : 1;
      q += c * w;
      if (x || y || z) s -= c * w / Math.sqrt(x * x + y * y + z * z);
    }
    return (seen[key] = { sum: s, charge: q });
  }
  function X(k) { return X0 + (X1 - X0) * (k - 0.5) / 8; }
  function Y(s) { return FOOT - (FOOT - TOP) * (Math.max(LOW, Math.min(HIGH, s)) - LOW) / (HIGH - LOW); }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = total(v.k, v.cut);
      return { sum: a.sum, charge: a.charge, say: v.cut ? "cut" : "whole" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], d = 208 / (2 * v.k + 1.1), cx = 116, cy = 124, i, x, y, p = [];
      var half = v.k * d, id = "grow-the-cube-cut", hex = v.cut ? MARK : BAD, side = v.cut ? half : half + d / 2;
      out.push('<defs><clipPath id="' + id + '"><rect x="' + (cx - side).toFixed(1) + '" y="' + (cy - side).toFixed(1) + '" width="' + (2 * side).toFixed(1) + '" height="' + (2 * side).toFixed(1) + '"/></clipPath></defs>');
      out.push('<g clip-path="url(#' + id + ')">');
      for (x = -v.k; x <= v.k; x++) for (y = -v.k; y <= v.k; y++) {
        i = (x + y) % 2;
        out.push('<circle cx="' + (cx + d * x).toFixed(1) + '" cy="' + (cy - d * y).toFixed(1) + '" r="' + (d * (i ? 0.56 : 0.38)).toFixed(1) + '" fill="' + (i ? CL : NA) + '" stroke="#1a1a1a" stroke-width="' + (x || y ? 0.6 : 2) + '"/>');
      }
      out.push("</g>");
      out.push('<rect x="' + (cx - side).toFixed(1) + '" y="' + (cy - side).toFixed(1) + '" width="' + (2 * side).toFixed(1) + '" height="' + (2 * side).toFixed(1) + '" style="fill:none;stroke-width:1.6;' + ink("stroke", hex) + '"/>');
      [1.2, 1.4, 1.6, 1.8, 2.0, 2.2].forEach(function (s) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + Y(s).toFixed(1) + '" x2="' + X1 + '" y2="' + Y(s).toFixed(1) + '"/>', word(X0 - 5, Y(s) + 4, s.toFixed(1), "end", "num"));
      });
      out.push('<line x1="' + X0 + '" y1="' + Y(M).toFixed(1) + '" x2="' + X1 + '" y2="' + Y(M).toFixed(1) + '" style="stroke:var(--ink, #1a1a1a);stroke-width:1.2;stroke-dasharray:5 4"/>');
      out.push(word(X0, 13, t.lang === "vi" ? "tổng" : "sum", "start", "num"));
      for (i = 1; i <= 8; i++) {
        out.push(word(X(i), FOOT + 15, String(i), "middle", "num"));
        if (i <= v.k) p.push(X(i).toFixed(1) + "," + Y(total(i, v.cut).sum).toFixed(1));
      }
      out.push('<polyline points="' + p.join(" ") + '" style="fill:none;stroke-width:2;' + ink("stroke", hex) + '"/>');
      p.forEach(function (s, j) {
        var c = s.split(",");
        out.push('<circle cx="' + c[0] + '" cy="' + c[1] + '" r="' + (j === p.length - 1 ? 5 : 3) + '" style="stroke:none;' + ink("fill", hex) + '"/>');
      });
      return decimals(out.join(""), t);
    }
  };
})());
