/* S15, chapter 5: two atoms A and one atom B, with a bar for the number and a bar for the mass. The words are in figure.yaml. The still
   twin is figs/S15/s15-05-share-or-count.py. */
chbFigure("share-or-count", (function () {
  var W = 400, H = 210, A = "#B45309", B = "#1D4ED8", X0 = 20, LONG = 360;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, col) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (col ? " " + ink("fill", col) : "") + '>' + s + "</text>";
  }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function rect(x, y, w, h, hex, tint) {
    return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" rx="2" fill="' + hex + '" fill-opacity="' + tint + '" stroke-width="1" ' + ink("stroke", hex) + "/>";
  }
  function ball(x, y, r, hex, s) {
    return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r.toFixed(1) + '" fill="' + hex + '" fill-opacity="0.3" stroke-width="1" ' + ink("stroke", hex) + "/>" + text("lab", x, y + 4, s);
  }
  function bar(y, share, name, t) {                           // a bar cut into the part of A and the part of B
    var cut = X0 + LONG * share / 100, out = text("lab", X0, y - 7, name, "start");
    out += rect(X0, y, cut - X0, 30, A, 0.3) + rect(cut, y, X0 + LONG - cut, 30, B, 0.25);
    if (cut - X0 > 62) out += text("lab", (X0 + cut) / 2, y + 20, "A " + t.num(share, 1) + "\u00a0%");
    if (X0 + LONG - cut > 62) out += text("lab", (X0 + LONG + cut) / 2, y + 20, "B " + t.num(100 - share, 1) + "\u00a0%");
    return out;
  }
  function size(m) { return 11 + 2.1 * Math.sqrt(m); }        // a heavy atom is drawn larger, and this is no true size
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var mass = Math.round(1000 * 2 * v.a / (2 * v.a + v.b)) / 10;
      return { number: 66.7, mass: mass, say: v.a === v.b ? "equal" : v.a < v.b ? "light" : "heavy" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", p = size(v.a), q = size(v.b);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(ball(200 - p - q + 3, 32, p, A, "A") + ball(200 + p + q - 3, 32, p, A, "A") + ball(200, 32, q, B, "B"));
      out.push(bar(88, 200 / 3, vi ? "theo số nguyên tử" : "by number of atoms", t));
      out.push(bar(154, m.mass, vi ? "theo khối lượng" : "by mass", t));
      return out.join("");
    },
  };
})());
