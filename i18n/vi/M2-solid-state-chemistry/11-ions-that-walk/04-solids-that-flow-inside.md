---
title: Những chất rắn chảy ở bên trong
source: content/M2-solid-state-chemistry/11-ions-that-walk/04-solids-that-flow-inside.md
source_hash: 87bf8524
translator: agent:vi-2026-12
reviewed_by: ""
---

Faraday đã tìm ra không chỉ một chất rắn như thế. Năm 1833 ông thấy silver sulfide (bạc sunfua) dẫn điện tốt khi nóng, và lại mất khả năng ấy khi nguội đi [@faraday1849]. Kim loại thì ngược lại. Suốt tám mươi năm, không ai nói được chuyện gì đang diễn ra, vì không ai nhìn được vào bên trong.

## Một cú nhảy vọt ở 147 °C {#sec:hop-jump}

Silver iodide cho thấy rõ nhất. Hãy làm ấm nó từ từ, và độ dẫn điện của nó tăng từ từ, như ở muối. Ở 147 °C nó nhảy vọt lên khoảng 4000 lần [@wikipediafastion2026; @yamamoto2017]. Từ đó trở lên, nó lớn hơn 100 S/m [@zhang2015agi], gấp hai mươi lần nước biển. Chất rắn không nóng chảy ở đó. Một tinh thể mới đã hình thành.

::: figure fig:hop-jump {fig=m2-11-silver-iodide-jumps width=1}
Độ dẫn điện của silver iodide. Độ cao của cú nhảy vọt và giá trị ở phía nóng là số đo.
:::

Ở dạng lạnh, mỗi ion bạc nằm giữa bốn ion iodide, và ion nào cũng có chỗ riêng của mình [@cod1529745]. Một chất rắn như thế phải có khuyết tật thì mới có gì chuyển động được. Ở dạng nóng, các ion iodide đứng ở các đỉnh và ở tâm một khối lập phương [@cod1509384]. Còn bạc? Khó nói được nó ở đâu. Và mấu chốt chính là ở đó.

## Nhiều chỗ hơn ion {#sec:hop-more-places}

Hãy đếm các chỗ. Khối lập phương của dạng nóng chứa hai ion iodide, nên nó cần hai ion bạc. Trên mỗi mặt có bốn chỗ mà ở đó một ion bạc có bốn ion iodide chung quanh, chỗ nào cũng tốt như nhau. Một mặt là của chung hai khối, vậy một khối có $6 \times 4/2 = 12$ chỗ.

::: figure fig:hop-places {fig=m2-11-more-places-than-ions width=1}
Một khối lập phương của silver iodide nóng. Những chỗ chạm nhau qua một cửa sổ chung được nối bằng các đoạn thẳng. Cạnh 510,6 pm [@cod1509384].
:::

Hai ion cho mười hai chỗ: 83 phần trăm bỏ trống. Hãy so với muối ở 1000 K, ở đó cứ 10 000 chỗ mới có một chỗ trống. Ở đây không cần khuyết tật nào. Sự trống trải là một phần của chính tinh thể. Còn có thêm những chỗ khác nữa, với ba hoặc sáu hàng xóm, và các ion bạc đi ngang qua chúng trên đường [@wikipediasilveriodide2026].

Vậy các ion bạc không có trật tự. Chúng nhảy từ chỗ này sang chỗ khác giữa những ion iodide vẫn đứng yên trong hình mẫu của mình. Trong cùng một tinh thể có một bộ khung rắn và một phần đang chảy.

::: definition def:hop-fast-ion (Chất dẫn ion nhanh) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Chất dẫn ion nhanh** là một chất rắn dẫn điện bằng ion tốt gần như một dung dịch muối hoặc một muối nóng chảy. Nó có ba dấu hiệu:

1. Số chỗ như nhau nhiều hơn số ion chuyển động.
2. Những ngọn đồi giữa các chỗ ấy thấp.
3. Các ion còn lại làm thành một bộ khung đứng vững.
:::

Không có ranh giới rõ rệt. Khoảng thường gặp là từ 0,01 đến 10 S/m ở nhiệt độ phòng, và vài chất rắn còn tốt hơn [@wikipediafastion2026].

::: example ex:hop-silver (Bạc chuyển động nhanh đến đâu?)
*Silver iodide nóng có 100 S/m ở 420 K. Khối lập phương có cạnh 510,6 pm và chứa hai ion bạc. Tìm $D$. Rồi tìm số cú nhảy trong một giây, với bước dài 180,5 pm đến chỗ kế bên.*

*Các hạt tải.* Mọi ion bạc đều được tính:
$$ n = \frac{2}{(\qty{5.106e-10}{m})^3} = \qty{1.50e28}{m^{-3}} . $$

*Hệ số khuếch tán.* Hãy đảo ngược định luật Nernst và Einstein:
$$ D = \frac{\kappa k_\mathrm{B}T}{nq^2} = \frac{100 \times \qty{1.381e-23}{} \times 420}{\qty{1.50e28}{} \times (\qty{1.602e-19}{})^2} = \qty{1.5e-9}{m^2/s} . $$

*Các cú nhảy.* $\Gamma = 6D/s^2 = \qty{2.8e11}{s^{-1}}$, tức mỗi 3,6 ps một cú.

*Nhìn lại.* Trong nước ở 25 °C, một ion bạc có $\qty{1.69e-9}{m^2/s}$ (@sec:mob-two-jobs). Vậy bạc đi qua chất rắn này nhanh gần bằng đi qua nước. Và với $10^{13}$ lần thử trong một giây, cứ khoảng 36 lần thử thì có một lần nhảy được. Ở muối là một trong 11 000, mà lại ở nhiệt độ cao hơn nhiều.
:::

Các ion này không nhảy lần lượt mà chẳng để ý gì đến hàng xóm, như định luật đòi hỏi. Vậy hãy coi 3,6 ps là một cái nhìn đầu tiên.

## Đó là ion, hay là electron? {#sec:hop-weigh}

Đồng hồ đo cho thấy có dòng điện. Nó không nói ai chở dòng điện ấy. Có thể là electron, như trong kim loại. Làm sao biết được?

Bạn đem cân. Khi một ion bạc chở dòng điện, bạc phải đi cùng với nó. Hãy cho một dòng điện đi qua một tấm bạc, rồi qua chất rắn, rồi qua một tấm bạc thứ hai. Tấm thứ nhất mất bạc, và tấm thứ hai được thêm đúng khối lượng ấy. Cứ 96,5 C do ion chở thì phải có 108 mg bạc di chuyển. Nếu electron chở, không khối lượng nào thay đổi. Từ năm 1914, Carl Tubandt viết về dòng điện trong tinh thể của các muối [@tubandt1914], và phương pháp này mang tên ông. Năm 1972, với một chất rắn làm từ silver iodide và một phosphate của bạc, dẫn điện ngay ở 25 °C, phương pháp ấy cho tỉ lệ của ion bạc là 1,00 [@takahashi1972].

Vậy một chất dẫn điện tốt không nhất thiết là kim loại. Hãy xem ai đang đi trước khi đặt tên cho nó.

## Những ngọn đồi thấp {#sec:hop-low-hills}

Có nhiều chỗ trống vẫn chưa đủ. Trong fluorite, cứ hai khối lập phương của ion fluoride thì một khối trống (@sec:hol-all-small), vậy mà ở nhiệt độ phòng hầu như không có gì chạy. Dấu hiệu thứ hai là một ngọn đồi thấp.

::: example ex:hop-low-hill (0,10 hay 0,60 eV)
*Hai chất rắn đều có $10^{13}$ lần thử trong một giây ở 300 K, một chất có ngọn đồi 0,10 eV, chất kia 0,60 eV. Một ion nhảy bao nhiêu lần?*

$$ \begin{aligned} \Gamma_1 &= 10^{13}\,\mathrm{e}^{-\qty{0.10}{}/\qty{0.02585}{}} = \qty{2.1e11}{s^{-1}} , \\ \Gamma_2 &= 10^{13}\,\mathrm{e}^{-\qty{0.60}{}/\qty{0.02585}{}} = \qty{830}{s^{-1}} . \end{aligned} $$

*Nhìn lại.* Tỉ số là 250 triệu. Năm phần mười electronvolt ngăn cách một chất rắn dẫn điện như dung dịch với một chất rắn chặn dòng điện lại.
:::

Vì sao các ngọn đồi trong silver iodide nóng lại thấp như vậy? Hãy so điểm hẹp nhất với chính cái chỗ. Trong muối, khoảng cách đến các hàng xóm co từ 282 xuống 230 pm, tức 18 phần trăm. Trong silver iodide nóng, nó co từ 285 xuống 271 pm, chỉ 5 phần trăm. Trên đường đi, ion hầu như không bị ép. Ngoài ra, ion bạc và ion iodide đều mềm (@sec:hol-soft), và các electron của chúng biết nhường.

Các chất rắn khác đến đó bằng cách khác. *Beta-alumina* là một oxide của nhôm và natri. Nó gồm những khối đặc, xen giữa là những lớp thưa, và các ion sodium chạy trong các lớp thưa ấy (@fig:hop-frame). Có nhiều chỗ hơn ion, và còn có cả vài ion sodium nhiều hơn mức công thức cần [@wikipediabetaalumina2026]. Ngọn đồi là 0,16 eV, và ở 25 °C tinh thể có khoảng 2 S/m dọc theo các lớp [@fielder1974]. Theo hướng cắt ngang các lớp thì nó gần như đóng kín. Trong một khối gồm nhiều hạt nhỏ, các lớp chỉ về đủ mọi hướng, và ở 300 °C nó dẫn kém một tinh thể nguyên vẹn từ ba đến năm lần [@zhu2021].

::: figure fig:hop-frame {fig=m2-11-frame-and-flow width=1}
Hai loại khung. Bên trái: lối đi theo mọi hướng, vẽ phẳng. Bên phải: một lớp giữa hai bức tường.
:::

Trong một chất rắn gồm rubidium (rubiđi), bạc và iodine (iot), ngọn đồi chỉ là 0,11 eV [@arzigian1980]. Ở đây còn có thêm một chuyện. Khi nhiều ion ở sát nhau, một ion đang leo lên được một ion đang lăn xuống đẩy giúp. Vài ion đi với nhau thành nhóm, và ngọn đồi của cả nhóm thấp hơn ngọn đồi của từng ion [@he2017].

::: figure fig:hop-check-marks {fig=m2-11-check-three-marks width=0.8}
Bốn chất rắn bịa ra.
:::

::: check chk:hop-three-marks
1. Chất rắn nào trong @fig:hop-check-marks là chất dẫn ion nhanh? Mỗi chất còn lại thiếu gì?
2. Ở 147 °C, độ dẫn điện của silver iodide nhảy vọt lên. Ở đó tinh thể được thêm dấu hiệu nào trong ba dấu hiệu?
3. Một dòng điện đi qua một chất rắn nằm giữa hai tấm bạc, và không tấm nào thay đổi khối lượng. Ai đã chở dòng điện?
4. Đồng dẫn điện tốt hơn khi lạnh đi, còn beta-alumina thì khi ấm lên. Vì sao?
:::
