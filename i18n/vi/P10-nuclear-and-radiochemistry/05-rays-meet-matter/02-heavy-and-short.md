---
title: Nặng và ngắn
source: content/P10-nuclear-and-radiochemistry/05-rays-meet-matter/02-heavy-and-short.md
source_hash: e5e71a4e
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy lăn một quả bóng bowling qua một căn phòng đầy bóng bàn. Nó đi thẳng, dù va phải bao nhiêu quả, và mỗi cú va lấy của nó một chút. Sau một lúc thì nó đứng yên. Mọi quả bóng bowling có cùng tốc độ đều đứng yên *ở cùng một chỗ*, vì quả nào cũng đã trả hàng nghìn khoản nhỏ, và hàng nghìn khoản nhỏ cộng lại thành gần như cùng một hoá đơn. Một hạt alpha giữa các electron cũng làm như vậy.

## Đi thẳng {#sec:rys-straight-on}

Một hạt alpha nặng bằng 7294 electron. Nó có thể mất nhiều nhất bao nhiêu trong một cú va? Hãy cho nó gặp thẳng một electron. Nhìn từ hạt alpha, electron bay tới với tốc độ $v$ và bật lại với tốc độ $v$. Nhìn từ căn phòng thì sau đó electron bay đi với tốc độ $2v$. Vậy nó lấy đi
$$ E_\text{nhiều nhất} = \tfrac12 m (2v)^2 = \frac{4m}{M_\alpha}\,E , $$ {#eq:rys-most}
và với $4/7294$ thì đó là 0,055 phần trăm số mà hạt alpha có. Từ 5,49 MeV, đó là 3,0 keV. *Ngay cả cú va mạnh nhất cũng không lấy đến một phần nghìn.* Vậy phải có ít nhất 1800 cú, và vì gần như mọi cú đều yếu hơn nhiều, nên con số là hơn một trăm nghìn.

::: figure fig:rys-crowd {fig=p10-05-alpha-against-the-crowd width=1}
Một hạt alpha trong đám đông electron. Nó đi thẳng, còn các electron văng sang hai bên. Các hạt nhân không được vẽ: trong hàng nghìn hạt alpha mới có một hạt đến gần một hạt nhân, và khi ấy nó rẽ ngoặt.
:::

Cũng vì thế mà không gì làm nó lệch hướng. Thứ duy nhất làm được là một hạt nhân nặng hơn chính hạt alpha. Những cuộc gặp như thế hiếm. Ở Manchester, chính chúng đã làm lộ ra hạt nhân (@sec:a-small-heavy-centre).

::: definition def:rys-range (Quãng chạy) {lean="none: một định nghĩa"}
**Quãng chạy của một hạt mang điện** là độ sâu mà ở đó nó đã mất hết năng lượng và dừng lại. Quãng chạy phụ thuộc vào loại hạt, vào năng lượng của hạt và vào vật liệu.
:::

Hạt alpha của radon-222 (rađon) có quãng chạy 4,2 cm trong không khí, 43 µm trong nước và 24 µm trong nhôm [@niststar2026]. Ba con số này trông như chẳng có gì chung. Hãy nhân mỗi con số với khối lượng riêng của vật liệu:

| Vật liệu | Quãng chạy | Khối lượng riêng, g/cm³ | Quãng chạy × khối lượng riêng, mg/cm² |
| :-- | ---: | ---: | ---: |
| không khí | 4,15 cm | 0,001205 | 5,0 |
| nước | 43 µm | 1,00 | 4,3 |
| nhôm | 24,4 µm | 2,70 | 6,6 |

Table: Cùng một hạt alpha, 5,49 MeV, trong ba vật liệu [@niststar2026].

Bây giờ chúng gần bằng nhau. Cái chặn hạt lại là số electron mà hạt gặp, và một gam của bất cứ thứ gì cũng có số electron gần như nhau. Vì vậy những người làm việc với các tia cho bề dày dưới dạng *khối lượng trên mỗi diện tích*, và ta cũng sẽ làm thế với photon.

Điều này cũng trả lời một phần câu hỏi mở chương mà không cần phòng thí nghiệm. Giấy viết có 80 g trên mỗi mét vuông, tức là 8,0 mg/cm². Hạt alpha cần khoảng 5. *Nó đi được quá nửa bề dày tờ giấy một chút.*

## Phần lớn nằm ở cuối đường {#sec:rys-at-the-end}

161 000 cặp ấy rải ra trên đường đi như thế nào? Bạn có thể nghĩ là đều nhau, như một chiếc ô tô đốt xăng. @fig:rys-loss nói là không.

::: figure fig:rys-loss {fig=p10-05-loss-along-the-way width=1}
Số cặp ion trên mỗi milimét đường đi của một hạt alpha 5,49 MeV trong không khí. Đường cong là một mô hình: chúng tôi cộng dồn đường đi từ các bảng về độ mất năng lượng [@niststar2026], với 34 eV cho mỗi cặp.
:::

Lúc đầu, hạt tạo ra khoảng 2500 cặp trên một milimét. Sau 3 cm là 4700, và ngay trước khi kết thúc là 7200. Rồi mọi chuyện chấm dứt trong khoảng bốn milimét. Lí do nằm ở @sec:rys-pull-in-passing. *Một hạt chậm hơn ở lại bên mỗi electron lâu hơn, giật lâu hơn, và lấy ra nhiều hơn.* Thế là nó càng chậm lại. Chỉ ở đoạn cuối cùng, khi nó đủ chậm để bắt lấy electron và giữ lại, điện tích của nó mới giảm, và cái giật giảm theo.

Rồi sao nữa? Với hai electron, nó là một nguyên tử helium (heli), nằm yên giữa các nguyên tử khác. Gần như toàn bộ helium trong bóng bay ngày lễ đã bắt đầu như thế, là những hạt alpha bị chặn lại trong đá.

## Dày và ngắn, mảnh và dài {#sec:rys-tracks}

Buồng mây là một cái hộp đựng hơi lạnh chỉ chực hoá thành sương. Chỗ nào có ion thì các giọt bắt đầu ở đó, và nhờ vậy đường đi của một hạt đơn lẻ hiện ra trong chốc lát thành một vạch trắng. Charles Wilson nảy ra ý này trên một ngọn núi ở Scotland năm 1894, từ ánh sáng trong mây, và năm 1927 ông được chia một giải Nobel cho nó [@wikipediacloudchamber2026].

::: figure fig:rys-tracks {fig=p10-05-tracks-in-a-cloud-chamber width=1}
Các vết trong một buồng mây trên đỉnh Pic du Midi, cao 2877 m trong dãy Pyrénées. Tác giả bức ảnh đã gọi tên chúng: *a* là một hạt alpha, *b* là một proton, và *c* là những electron mà proton ấy làm văng ra. Ảnh: Cloudylabs, CC BY-SA 3.0, có sửa đổi [@cloudylabs2014].
:::

Bạn đọc được ba điều từ một vạch như thế. Nó *dày* đến đâu cho biết mỗi milimét có bao nhiêu cặp. Nó *dài* đến đâu cho biết quãng chạy. Và nó *thẳng* đến đâu cho biết hạt nặng đến mức nào. Hạt alpha có vết ngắn nhất và dày nhất. Trong @sec:rys-lab-tracks, bạn sẽ đọc trọn một bức ảnh như thế này.

## Bên ngoài và bên trong {#sec:rys-outside-inside}

Hạt alpha có nguy hiểm không? Trước hết hãy hỏi nó đến từ đâu (@fig:rys-skin).

::: figure fig:rys-skin {fig=p10-05-skin-lung-paper width=1}
Ba lớp trên cùng một thang, kèm quãng chạy của một hạt alpha 5,49 MeV. Bên trái là da. Ở giữa là lớp lót ẩm của phổi, nơi không có lớp chết nào phủ trên các tế bào. Bên phải là một tờ giấy.
:::

Da bạn tận cùng bằng một lớp tế bào chết, dày 10 đến 40 µm trên phần lớn cơ thể, và dày hơn ở lòng bàn tay [@wikipediastratumcorneum2026]. Luật của Mỹ tính liều cho da ở độ sâu 70 µm [@cfr201003]. Một hạt alpha của radon-222 đến từ bên ngoài thì kết thúc ở 43 µm trong một thứ giống như nước, và trước đó nó còn phải qua lớp không khí và chiếc áo. Phần lớn năng lượng của nó đi vào những tế bào vốn đã chết. *Từ bên ngoài, nó hầu như không làm được gì.*

Từ bên trong thì mọi chuyện đảo ngược. Trong phổi không có lớp chết nào chắn đường. Hạt tiêu toàn bộ năng lượng trong vài tế bào sống, hàng nghìn cặp trên mỗi đoạn dài một phần nghìn milimét. Điều đã chặn nó rất tốt ở bên ngoài, là nó phải trả ở mỗi nguyên tử, nay làm cho nó thành tia tệ nhất trong ba tia. Trong Chương 6, nó được tính nặng gấp hai mươi lần một photon cùng năng lượng.

Vậy cùng một nguồn có thể vô hại ở phía bên kia một tờ giấy, và nguy hiểm khi là bụi trong không khí. Bụi không nằm yên một chỗ. Nó bám vào tay rồi từ đó vào miệng. *Vì thế những người làm việc với tia alpha sợ một ít bột rơi vãi hơn là một chùm tia.*

:::: check chk:rys-outside-or-inside
::: figure fig:rys-check-places {fig=p10-05-check-outside-or-inside width=1}
Cùng một nguồn hạt alpha ở ba chỗ, và mỗi chỗ một câu hỏi.
:::

1. Hãy trả lời câu hỏi của @fig:rys-check-places cho từng chỗ, kèm lí do trong một dòng.
2. Hạt alpha của radium-226 (rađi) có 4,78 MeV. Quãng chạy của nó trong không khí dài hơn hay ngắn hơn 4,2 cm?
3. Hạt alpha tạo ra nhiều ion nhất ở chỗ nào trên đường đi, và vì sao lại ở đó?
4. Một hạt alpha có quãng chạy 7,0 cm trong không khí. Lớp nhôm chặn được nó dày khoảng bao nhiêu? Hãy dùng bảng của mục này.
::::
