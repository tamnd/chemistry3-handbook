/* B2, chapter 6: where the 24 electrons of one glucose are at four stations; see figure.yaml. */
chbFigure("follow-the-electrons", (function () {
  var W = 460, H = 250, DOT = "#6D28D9", CARBON = "#B45309", AIR = "#1D4ED8", GREY = "#6B7280";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, hex) {
    return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function frame(x, y, w, h, hex) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="8" fill="none" stroke-width="1.8" ' + ink("stroke", hex) + "/>"; }
  // n dots around the middle (cx, cy), with a row of so many
  function dots(cx, cy, n, wide) {
    var out = "", i, rows = Math.ceil(n / wide);
    for (i = 0; i < n; i++) out += '<circle cx="' + (cx + (i % wide - (wide - 1) / 2) * 17).toFixed(1) + '" cy="' + (cy + (Math.floor(i / wide) - (rows - 1) / 2) * 17).toFixed(1) + '" r="5.5" ' + ink("fill", DOT) + "/>";
    return out;
  }
  // The count: four for each carbon atom, one for each hydrogen atom, minus two for each oxygen atom, minus the charge.
  function count(c, h, o, z) { return 4 * c + h - 2 * o - z; }
  var AT = [null,
    { n: 1, each: count(6, 12, 6, 0), trays: 0, name: ["glucose", "glucose"] },
    { n: 2, each: count(3, 3, 3, -1), trays: 4, name: ["2 pyruvate", "2 pyruvate"] },
    { n: 2, each: count(3, 5, 3, -1), trays: 0, name: ["2 lactate", "2 lactate"] },
    { n: 6, each: count(1, 0, 2, 0), trays: 0, name: ["6 carbon dioxide", "6 carbon dioxide"] }];
  function state(k) { var a = AT[k], c = a.n * a.each; return { carbon: c, trays: a.trays, oxygen: 24 - c - a.trays, say: "s" + k }; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return state(Math.round(v.stop)); },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = Math.round(v.stop), a = AT[s], out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k;
      out += text(85, 24, vi ? "trong hợp chất carbon" : "in carbon compounds", null, CARBON) + text(230, 24, vi ? "trên khay" : "on trays", null, DOT) + text(370, 24, vi ? "ở oxygen" : "on oxygen", null, AIR);
      if (a.n === 2) { for (k = 0; k < 2; k++) out += frame(15, 38 + 80 * k, 140, 72, CARBON) + dots(85, 74 + 80 * k, a.each, 6); }
      else out += frame(15, 38, 140, 152, s === 4 ? GREY : CARBON) + (a.each ? dots(85, 114, 24, 6) : text(85, 118, "0"));
      for (k = 0; k < 2; k++) out += frame(195, 60 + 60 * k, 70, 34, DOT) + (a.trays ? dots(230, 77 + 60 * k, 2, 2) : text(230, 81 + 60 * k, vi ? "rỗng" : "empty", null, GREY));
      out += frame(300, 38, 140, 152, s === 4 ? AIR : GREY) + (m.oxygen ? dots(370, 114, m.oxygen, 6) : text(370, 118, "0"));
      out += text(85, 210, a.name[vi ? 1 : 0], null, CARBON) + text(370, 210, s === 4 ? (vi ? "nước" : "water") : "", null, AIR);
      return out + text(230, 238, a.n + " × " + a.each + " + " + a.trays + " + " + m.oxygen + " = 24");
    },
  };
})());
