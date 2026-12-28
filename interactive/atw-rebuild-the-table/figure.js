/* F6, chapter 6: fifteen sums that hang on the weight of oxygen. See figure.yaml. */
chbFigure("atw-rebuild-the-table", (function () {
  var W = 460, H = 262, BLUE = "#1D4ED8", GREY = "#6B7280", BROWN = "#7C5A3A", X0 = 186, UNIT = 8.4;
  // name, name in Vietnamese, atoms of oxygen, weight of all the rest
  var ROWS = [
    ["ammonia", "ammonia", 0, 5.2],
    ["olefiant gas", "olefiant gas", 0, 5.3],
    ["gas from stagnant water", "khí từ nước tù", 0, 6.3],
    ["phosphuretted hydrogen", "hydrogen có phosphorus", 0, 8.2],
    ["ether", "ether", 0, 9.6],
    ["sulphuretted hydrogen", "hydrogen có lưu huỳnh", 0, 15.4],
    ["water", "nước", 1, 1],
    ["nitrous gas", "nitrous gas", 1, 4.2],
    ["gaseous oxide of carbone", "oxide của carbon", 1, 4.3],
    ["nitrous oxide", "nitrous oxide", 1, 8.4],
    ["alcohol", "alcohol", 1, 9.6],
    ["sulphureous acid", "acid sulfurous", 1, 14.4],
    ["nitric acid", "acid nitric", 2, 4.2],
    ["carbonic acid", "acid carbonic", 2, 4.3],
    ["sulphuric acid", "acid sulfuric", 2, 14.4]
  ];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }

  function X(sum) { return X0 + UNIT * (sum - 4); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var o = v.oxygen, is = function (n) { return Math.abs(o - n) < 1e-6; };
      return { water: 1 + o, acid: 4.3 + 2 * o, say: is(5.5) ? "old" : is(7) ? "new" : is(8) ? "today" : o < 5.5 ? "low" : o < 7 ? "between" : "high" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      function words(p, q, text, more) { out.push('<text class="lab" x="' + t.f2(p) + '" y="' + t.f2(q) + '" ' + (more || "") + ">" + text + "</text>"); }
      function line(p, q, r, s, more) { out.push('<line x1="' + t.f2(p) + '" y1="' + t.f2(q) + '" x2="' + t.f2(r) + '" y2="' + t.f2(s) + '" ' + (more || "") + "/>"); }
      [5, 10, 15, 20, 25, 30].forEach(function (s) {
        line(X(s), 6, X(s), 240, 'stroke="' + GREY + '" stroke-width="0.5" stroke-dasharray="2 3"');
        words(X(s), 254, t.num(s, 0), 'text-anchor="middle" ' + ink("fill", GREY));
      });
      ROWS.forEach(function (r, k) {
        var y = 14 + 15 * k + (r[2] ? 4 * r[2] : 0), hex = [GREY, BLUE, BROWN][r[2]], was = r[3] + 5.5 * r[2], now = r[3] + v.oxygen * r[2];
        words(6, y + 4, vi ? r[1] : r[0]);
        line(X(was), y, X(now), y, ink("stroke", hex) + ' stroke-width="3"');
        out.push('<circle cx="' + t.f2(X(was)) + '" cy="' + y + '" r="5" fill="none" stroke-width="1.2" ' + ink("stroke", hex) + "/>");
        out.push('<circle cx="' + t.f2(X(now)) + '" cy="' + y + '" r="3.2" ' + ink("fill", hex) + "/>");
        words(X(Math.max(was, now)) + 9, y + 4, t.num(now, 1), ink("fill", hex));
      });
      return out.join("");
    },
  };
})());
