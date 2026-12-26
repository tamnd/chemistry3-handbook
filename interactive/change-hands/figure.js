/* B2, chapter 9: an amino group goes from alanine to a helper, and from the helper to 2-oxoglutarate. See figure.yaml. */
chbFigure("change-hands", (function () {

  var W = 460, H = 250, INK = "#334155", TEAL = "#0E7490", RED = "#B91C1C", BROWN = "#B45309";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function bond(x1, y1, x2, y2, two) {
    var d = Math.hypot(x2 - x1, y2 - y1), nx = 2.6 * (y1 - y2) / d, ny = 2.6 * (x2 - x1) / d, out = "";
    (two ? [-1, 1] : [0]).forEach(function (k) {
      out += '<path stroke-width="1.7" ' + ink("stroke", INK) + ' d="M' + (x1 + k * nx).toFixed(1) + " " + (y1 + k * ny).toFixed(1) + "L" + (x2 + k * nx).toFixed(1) + " " + (y2 + k * ny).toFixed(1) + '"/>';
    });
    return out;
  }
  function disc(x, y, hex) { return '<circle fill="' + hex + '" fill-opacity="0.25" cx="' + x + '" cy="' + y + '" r="19"/>'; }
  var SAY = ["start", "tie", "loosen", "over", "half", "back1", "back2", "back3", "end"];
  var CA = 120, HC = 322, Y = 118, ACID = "COO\u207b", PLUS = "\u207a";

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = Math.round(v.step), whole = s % 4 === 0;
      return { held: s === 0 || s === 8 ? 0 : 1, tied: whole ? 0 : 1, free: 0, say: SAY[s] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = Math.round(v.step), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var state = s <= 4 ? s : 8 - s, second = s > 4;                     // the second half runs through the same pictures backwards
      var name = !second ? (s === 4 ? "pyruvate" : "alanine") : (s === 8 ? "glutamate" : "2-oxoglutarate");
      out.push(text("lab", CA, 26, name), text("lab", 385, 26, vi ? "phân tử trợ giúp" : "the helper"));
      // the partner: its carbon atom with the acid group and the rest
      out.push(bond(CA, Y, CA, Y + 44), text("lab", CA + 5, Y + 60, ACID));
      out.push(bond(CA, Y, 80, Y), text("lab", second ? 46 : 60, Y + 5, second ? "R\u2032" : "CH\u2083"));
      if (second) out.push(bond(60, Y, 80, Y));
      if (state < 2) out.push(bond(CA, Y, CA, Y - 32), text("lab", CA, Y - 38, "H"));
      // the ring of the helper, shaded while it holds the two electrons
      out.push('<rect x="368" y="' + (Y - 32) + '" width="78" height="64" rx="12" stroke-width="1.6" fill="' + (state === 2 ? "#1D4ED8" : INK) + '" fill-opacity="' + (state === 2 ? "0.28" : "0.08") + '" ' + ink("stroke", INK) + "/>");
      out.push(text("lab", 407, Y + (state === 2 ? -4 : 5), vi ? "vòng" : "ring"));
      if (state === 2) out.push('<circle ' + ink("fill", "#1D4ED8") + ' cx="399" cy="' + (Y + 14) + '" r="4.5"/><circle ' + ink("fill", "#1D4ED8") + ' cx="415" cy="' + (Y + 14) + '" r="4.5"/>');
      out.push(bond(HC, Y, 368, Y, state === 2));
      if (state === 0) {
        out.push(disc(206, Y, TEAL), bond(CA, Y, 190, Y), text("lab", 207, Y + 5, "NH\u2083" + PLUS));
        out.push(disc(262, Y, RED), bond(272, Y, HC, Y, true), text("lab", 262, Y + 5, "O"));
      } else if (state === 4) {
        out.push(disc(184, Y, RED), bond(CA, Y, 174, Y, true), text("lab", 184, Y + 5, "O"));
        out.push(disc(256, Y, TEAL), bond(274, Y, HC, Y), text("lab", 253, Y + 5, "H\u2083N" + PLUS));
      } else {
        out.push(disc(221, Y, TEAL), bond(CA, Y, 206, Y, state > 1), bond(236, Y, HC, Y, state === 1), text("lab", 222, Y + 5, "NH" + PLUS));
      }
      out.push(text("lab", HC, Y + 22, state === 3 || state === 4 ? "CH\u2082" : "CH"));
      var water = vi ? "nước rời đi" : "water leaves", cut = vi ? "nước đã vào" : "water has come in";
      var note = { 1: water, 2: vi ? "một proton ở ngoài" : "a proton is away", 3: vi ? "proton đã quay lại" : "the proton is back", 4: cut, 5: water, 6: vi ? "một proton ở ngoài" : "a proton is away", 7: vi ? "proton đã quay lại" : "the proton is back", 8: cut }[s];
      if (note) out.push(text("lab", 221, 62, note));
      out.push(text("lab", 221, H - 14, s <= 4 ? (vi ? "nửa thứ nhất" : "first half") : (vi ? "nửa thứ hai" : "second half")));
      return out.join("");
    },
  };
})());
