---
title: Bài tập
source: content/M2-solid-state-chemistry/12-making-solids/exercises.md
source_hash: f6d35542
translator: agent:vi-2026-12
reviewed_by: ""
---

Chỗ nào không nói gì khác, hãy dùng giá trị mô hình $D_\mathrm{eff} = \qty{1e-15}{m^2/s}$. Một năm có $3{,}16 \times 10^7$ s. Các năng lượng Gibbs tạo thành tính bằng kJ/mol ở 25 °C [@robie1995].

## Những bước đầu tiên

::: exercise exr:mks-three-micrometres {level=1 kind=computation}
Hai chất bột phản ứng, và lớp sản phẩm theo @eq:mks-root.

1. Một lớp dày 3 µm cần bao lâu?
2. Sau một ngày, lớp này dày bao nhiêu?
3. Ở một nhiệt độ thấp hơn, $D_\mathrm{eff}$ nhỏ hơn một trăm lần. Bây giờ 3 µm cần bao lâu?
4. Ước lượng mà không dùng công thức: một lớp 6 µm cần bao lâu, và một lớp 1,5 µm cần bao lâu?
:::

::: exercise exr:mks-allowed-table {level=1 kind=data}
| Chất rắn hoặc khí | $\Delta_\mathrm{f}G$ | Chất rắn | $\Delta_\mathrm{f}G$ |
| --- | ---: | --- | ---: |
| MgO | −569,3 | $\ce{MgTiO3}$ | −1484,4 |
| $\ce{TiO2}$, rutile | −888,8 | $\ce{MgCO3}$ | −1029,5 |
| $\ce{SiO2}$, thạch anh | −856,3 | $\ce{CaCO3}$ | −1128,5 |
| $\ce{CO2}$ | −394,4 | $\ce{CaMg(CO3)2}$ | −2161,3 |
| $\ce{MgSiO3}$ | −1458,3 | | |

1. Phản ứng $\ce{MgO + TiO2 -> MgTiO3}$ có được phép ở 25 °C không?
2. Phản ứng $\ce{MgCO3 + SiO2 -> MgSiO3 + CO2}$ có được phép ở 25 °C không?
3. Phản ứng $\ce{CaCO3 + MgCO3 -> CaMg(CO3)2}$ có được phép ở 25 °C không? Độ không đảm bảo của kết quả này là khoảng 2,6 kJ/mol.
4. Ở một trong ba phản ứng, câu trả lời thay đổi khi nóng lên. Đó là phản ứng nào, và làm sao bạn thấy điều đó mà không cần tính?
:::

::: exercise exr:mks-order-three-ways {level=1 kind=context views=true}
Hãy nhìn các hình vẽ trong @fig:mks-touch, @fig:mks-gel và @fig:mks-frame.

1. Trong hình nào ion kim loại phải đi xa nhất, và trong hình nào gần nhất?
2. Cho mỗi hình một độ dài tính bằng mét và một khoảng thời gian lấy từ @fig:mks-ladder.
3. Trong hình nào không ai phải xây một bộ khung mới?
4. Trong một bài báo, cùng một chất rắn được làm ra bằng hai trong ba cách này. Cách nào sẽ cần nhiều nhiệt hơn, và vì sao?
:::

::: exercise exr:mks-faces-of-spinel {level=1 kind=computation}
Ô mạng của spinel có 8 đơn vị $\ce{MgAl2O4}$, và cạnh của nó là 808 pm, tính từ thể tích của một mol [@robie1995]. Khối lượng mol là 142,27 g/mol.

1. Tính khối lượng riêng.
2. Các mặt của 1 g rộng bao nhiêu, nếu nó gồm những khối lập phương cạnh 0,50 µm?
3. Có bao nhiêu khối như thế?
4. Có người đo được 12 m² cho 1 g bột spinel. Những khối lập phương có diện tích như thế rộng bao nhiêu?
:::

## Hai ý cùng một lúc

::: exercise exr:mks-four-times-the-time {level=2 kind=derivation}
1. Dùng @eq:mks-root, chứng tỏ rằng sau thời gian gấp bốn, lớp dày gấp đôi, dù $D_\mathrm{eff}$ là bao nhiêu.
2. Chứng tỏ rằng khi ấy tốc độ $\mathrm d\ell/\mathrm dt$ còn một nửa.
3. Ở một lúc nào đó, lớp dày thêm 0,40 µm trong một giờ. Khi nó đã dày gấp năm, mỗi giờ nó dày thêm bao nhiêu?
4. Vẽ bề dày theo thời gian, rồi đánh dấu những điểm của câu 1 và câu 2 cùng độ dốc của chúng.
:::

::: exercise exr:mks-two-layers {level=2 kind=computation}
Giữa hai chất rắn có hai lớp sản phẩm, lớp này sau lớp kia (@fig:mks-problem-layers). Với các ion đi qua, một lớp có bề dày $\ell$ và hệ số $D$ cản lại một lượng $\ell/D$, giống như một điện trở.

1. Tính $\ell/D$ cho cả hai lớp. Lớp nào quyết định tốc độ?
2. Dòng ion tăng bao nhiêu lần, nếu không có lớp *dày*?
3. Dòng ion tăng bao nhiêu lần, nếu lớp *mỏng* chỉ dày một nửa?
4. Một người bạn nói: "Lớp dày là bức tường." Cách nhìn hình ấy sai ở đâu?
:::

::: figure fig:mks-problem-layers {fig=m2-12-problem-two-layers width=0.75}
Hai lớp giữa hai chất rắn, cho một bài tập. Các con số là bịa ra.
:::

::: exercise exr:mks-who-walks {level=2 kind=derivation views=true}
Magnesium oxide và titanium dioxide cho ra $\ce{MgTiO3}$. Giả sử các ion oxide ở lại, còn $\ce{Mg^2+}$ và $\ce{Ti^4+}$ đi ngược chiều nhau.

1. Cứ một $\ce{Ti^4+}$ thì có bao nhiêu $\ce{Mg^2+}$ đi? Vẽ lớp này với các ion, như trong @fig:mks-pass.
2. Viết phương trình ở phía magnesium oxide và phương trình ở phía titanium dioxide.
3. Cộng chúng lại. Còn lại gì?
4. Ranh giới cũ chia lớp mới theo tỉ lệ nào?
5. Bây giờ giả sử chỉ $\ce{Mg^2+}$ và $\ce{O^2-}$ đi, cùng với nhau. Toàn bộ chất rắn mới nằm ở phía nào của ranh giới cũ?
:::

::: exercise exr:mks-growth-curve {level=2 kind=data}
@fig:mks-problem-growth cho thấy bề dày của một lớp ở năm thời điểm. Các con số là bịa ra.

1. Đọc các điểm và lập một bảng gồm $\ell$ và $\ell/\sqrt t$. Định luật căn bậc hai có đúng không?
2. Tính $D_\mathrm{eff}$ theo m²/s.
3. Khi nào lớp này dày 10 µm?
4. Điểm đầu tiên hơi cao và điểm cuối cùng hơi thấp. Điều đó có chống lại định luật không?
:::

::: figure fig:mks-problem-growth {fig=m2-12-problem-growth width=0.75}
Bề dày theo thời gian, cho một bài tập.
:::

::: exercise exr:mks-only-by-exchange {level=2 kind=context}
Một câu chuyện bịa ra. Chất rắn $\ce{NaMO2}$ có những lớp M và oxygen, với sodium nằm giữa chúng. Chất rắn có lithium (liti) $\ce{LiMO2}$ được làm ra bằng hai cách. Đi từ các chất bột, khi nóng, nó có một cách sắp xếp khác, trong đó lithium và M ở chung trong mọi lớp. Đi từ $\ce{NaMO2}$ bằng cách đổi ion, nó có các lớp.

1. Theo những gì bạn biết được, chất nào trong hai chất rắn $\ce{LiMO2}$ có năng lượng Gibbs thấp hơn ở nhiệt độ cao ấy?
2. Vì sao chất có lớp không biến thành chất kia khi nó được làm ra?
3. Bạn dự đoán điều gì khi chất có lớp bị làm nóng?
4. Trong một viên pin, lithium phải đi vào và đi ra. Bạn sẽ chọn chất nào trong hai chất, và khi dùng nó bạn phải cấm điều gì?
:::

::: exercise exr:mks-grinding-sentence {level=2 kind=context}
Một trang web viết: "Trước phản ứng, người ta nghiền các chất bột. Việc này chỉ để trộn chúng."

1. Nêu ba điều mà việc nghiền làm thay đổi.
2. Theo @eq:mks-time, điều nào làm thời gian thay đổi nhiều nhất?
3. Có khi nào câu ấy đúng không?
4. Viết một câu tốt hơn, dài nhất là 25 chữ.
:::

## Cho một buổi tối dài

::: exercise exr:mks-line-then-root {level=3 kind=derivation}
Trong một lớp mỏng, phản ứng ở các mặt là phần chậm. Trong một lớp dày, chuyến đi là phần chậm. Hãy đưa cả hai vào một công thức: hai khoảng thời gian cho một mẩu mới nhỏ $\mathrm d\ell$ cộng lại với nhau,
$$ \mathrm dt = \frac{\mathrm d\ell}{k} + \frac{\ell\,\mathrm d\ell}{D_\mathrm{eff}} , $$
với một hằng số $k$ tính bằng m/s.

1. Lấy tích phân từ 0 đến $\ell$.
2. Với một lớp mỏng lúc bắt đầu thì còn lại định luật nào, và với một lớp đã dày thì còn lại định luật nào?
3. Ở bề dày nào thì hai phần bằng nhau?
4. Lấy $k = \qty{1.0e-9}{m/s}$ và giá trị mô hình của $D_\mathrm{eff}$. Tính cả hai phần cho 100 nm, cho bề dày của câu 3 và cho 100 µm.
5. Một nhóm theo dõi 100 nm đầu tiên và thấy một đường thẳng theo thời gian. Một nhóm khác theo dõi một lớp 100 µm và thấy căn bậc hai. Họ cãi nhau. Bạn nói gì với họ?
:::

::: exercise exr:mks-one-second {level=3 kind=estimation}
Hạt phải nhỏ đến đâu để phản ứng xong trong một giây?

1. Tính bằng giá trị mô hình. So sánh với @fig:mks-time.
2. Như thế là bao nhiêu ô mạng MgO, với cạnh 421 pm?
3. Trong một gam có bao nhiêu hạt như thế, với khối lượng riêng 3,58 g/cm³?
4. Làm lại với $D_\mathrm{eff} = \qty{1e-18}{m^2/s}$. Kết quả nói gì về việc nghiền?
:::

::: exercise exr:mks-gel-water {level=3 kind=computation}
Một gel silica trông khô mà vẫn giữ nước. Một nhà hoá học làm nóng 1,000 g gel ấy cho đến khi khối lượng không đổi nữa. Còn lại 0,800 g $\ce{SiO2}$.

1. Cứ một mol $\ce{SiO2}$ thì đã có bao nhiêu mol nước? Khối lượng mol là 60,08 và 18,02 g/mol.
2. Viết công thức của gel dưới dạng $\ce{SiO2}\cdot x\ce{H2O}$.
3. Một gel *ướt* 100 cm³ chứa 5,0 g silica. Lấy 2,2 g/cm³ cho silica rắn. Chất rắn chiếm bao nhiêu phần của chỗ ấy?
4. Các cạnh của gel ướt co lại bao nhiêu lần, nếu nó mất hết chất lỏng và hết lỗ rỗng mà vẫn giữ hình dạng?
5. Vụ cá cược năm 1931 là chuyện làm sao cho không co lại. Nếu gel của câu 3 thành aerogel, lỗ rỗng chiếm bao nhiêu phần?
:::

::: exercise exr:mks-four-answers {level=3 kind=context}
Bản tóm tắt này là bịa ra.

> "Những tấm oxide phân lớp có potassium được giữ trong một chất lỏng chứa ion sodium. Dưới kính hiển vi, các tấm vẫn giữ đường viền của mình. Trong giản đồ tia X, khoảng cách giữa các lớp đã giảm từ 0,84 xuống 0,72 nm, còn các khoảng cách bên trong lớp thay đổi chưa đến một phần trăm. Ba phần trăm potassium vẫn còn ở đó. Khi các chất bột có cùng thành phần được làm nóng chung với nhau, người ta thu được một cấu trúc khác."

1. Trả lời bốn câu hỏi của @sec:mks-four-questions.
2. Bạn tìm thấy những dấu hiệu nào của một bộ khung được giữ lại, trong ba dấu hiệu?
3. Vì sao các lớp lại gần nhau hơn?
4. Câu cuối của bản tóm tắt chứng minh điều gì, và không chứng minh điều gì?
5. Nêu thêm một phép đo mà bạn muốn thấy.
:::

::: exercise exr:mks-diamond {level=3 kind=context}
"Silicon được kéo ra từ chất nóng chảy. Carbon đứng ngay trên nó trong bảng tuần hoàn. Vậy sao không kéo kim cương ra từ carbon nóng chảy?" Hãy nghĩ đến một cái nồi hở ở áp suất của không khí.

1. Than chì thấp hơn kim cương 2,9 kJ/mol ở 25 °C và 1 bar (@sec:ice-diamond). Bạn dự đoán dạng nào đi ra từ một chất lỏng có đủ thời gian để chọn?
2. Ở áp suất của không khí, carbon rắn thành chất khí ở gần 3900 K, trước khi nó nóng chảy [@wikipediacarbon2026]. Điều này làm gì với kế hoạch trên?
3. Áp suất thay đổi điều gì ở câu 1?
4. Người ta cũng làm kim cương ở áp suất thấp từ một chất khí, từng nguyên tử một. Sao lại được, dù than chì thấp hơn? Hãy dùng ý của @fig:mks-heat.
5. Phát biểu quy tắc: khi nào thì kéo được một tinh thể ra từ chất nóng chảy của nó?
:::
