---
title: Từ ô mạng đến cái cân
source: content/M2-solid-state-chemistry/01-cubes-from-a-salt-shaker/05-from-the-cell-to-the-scale.md
source_hash: 4022552c
translator: agent:vi-2026-12
reviewed_by: ""
---

Ô mạng của muối nhỏ đến mức một milimét khối chứa $5{,}6 \times 10^{18}$ ô. Cân nhà bếp thô đến mức nó không nhận ra một hạt muối lẻ. Giữa hai thứ ấy có một cây cầu, và một dòng tính toán là đi qua được. Đó là phép thử có ích nhất trong cả tập này. Có người đưa bạn xem một ô mạng, có màu có bóng, và nói rằng chất rắn trông như thế. Bạn cầm bút chì lên và hỏi: *nó có nặng đúng như thế không?*

## Một con số mà cả hai bên đều cho được {#sec:cub-one-number}

Khối lượng riêng của một ô mạng và của một thìa đầy là như nhau, vì cả thìa làm bằng các ô mạng chứ không bằng gì khác. Vậy hãy tính nó cho một ô.

- Trong ô có gì? Có $Z_\mathrm{f}$ đơn vị công thức. Trong nhiều bài báo, số này được gọi là $Z$. Chúng tôi thêm chữ f nhỏ, vì $Z$ đã là số proton trong hạt nhân.
- Chúng nặng bao nhiêu? Một mol đơn vị công thức có khối lượng $M$. Vậy một đơn vị nặng $M/N_\mathrm{A}$, và cả ô nặng gấp $Z_\mathrm{f}$ lần.
- Ô lớn bao nhiêu? Khối lập phương có $V = a^3$. Hộp có ba góc vuông thì $V = abc$. Nếu một góc $\beta$ bị xiên thì $V = abc\sin\beta$.

Lấy khối lượng chia cho thể tích:
$$ \rho = \frac{Z_\mathrm{f}\,M}{N_\mathrm{A}\,V}. $$ {#eq:cub-density}

::: figure fig:cub-cell-to-scale {fig=m2-01-cell-to-scale width=1}
Từ ô mạng đến khối lượng riêng qua năm khung, với các con số của muối. Mọi thứ ở bên trái đến từ tia X và từ bảng khối lượng, còn khung cuối thì kiểm tra được bằng cái cân.
:::

::: example ex:cub-density-of-salt (Khối lượng riêng của muối, không cần cân)
**Khối lượng từ một độ dài.** *Khối lập phương của muối có cạnh 564,01 pm và chứa bốn NaCl. Từ đó suy ra khối lượng riêng nào?*

*Lời giải.* Với $M = \qty{58.44}{g/mol}$, $a = \qty{564.01}{pm}$ và $Z_\mathrm{f} = 4$, ta được
$$ \rho = \frac{Z_\mathrm{f}M}{N_\mathrm{A}a^3} = \qty{2.16}{g/cm^3}. $$

*Kiểm tra.* Cuốn Handbook of Mineralogy cho 2,168 g/cm³ đối với một mẩu muối mỏ đã được đo [@handbookhalite], còn ta tính ra 2,164. Hai số khớp nhau trong vòng hai phần nghìn. Con số này không dùng đến cái cân nào, và con số kia không dùng đến tia X.
:::

W. L. Bragg đã đi qua cây cầu này theo chiều ngược lại. Năm 1913, chưa ai biết cạnh của một ô mạng nào, vì chưa ai biết sóng của tia X dài bao nhiêu. Nhưng ông biết khối lượng riêng của muối, khối lượng mol và số $N_\mathrm{A}$. Khi đã tìm ra rằng trong khối lập phương có bốn NaCl, ông lấy được $a$ từ @eq:cub-density, và từ $a$ ông có bước sóng [@bragg1922]. Cây thước đầu tiên cho các nguyên tử được làm ra bằng một cái cân.

## Một bảng số, và một đơn vị cũ {#sec:cub-a-table}

Đây là những ô mạng mà bạn sẽ còn gặp nhiều lần. Trong các tệp, cạnh được ghi bằng ångström, một đơn vị có từ thời những ô mạng đầu tiên và đến nay vẫn dùng. Một ångström, 1 Å, là 100 pm hay 0,1 nm. Trong tập này, mọi độ dài đều ghi bằng picômét. Chỉ riêng bảng này có cả hai.

| Chất rắn | Tệp | Cạnh theo Å, như trong tệp | Cạnh theo pm | $Z_\mathrm{f}$ | Khối lượng riêng từ ô mạng, g/cm³ |
| ---------------- | ---------- | ------------ | ------------ | ----- | ------------ |
| NaCl | 9003308 | 5,6401 | 564,01 | 4 | 2,164 |
| KCl | 9003112 | 6,2879 | 628,79 | 4 | 1,992 |
| CsCl | 9008789 | 4,123 | 412,3 | 1 | 3,989 |
| CaF₂ | 2300449 | 5,4632 | 546,32 | 4 | 3,180 |
| ZnS, sphalerite | 9000107 | 5,4093 | 540,93 | 4 | 4,089 |
| TiO₂, rutile | 9004141 | 4,593; 2,959 | 459,3; 295,9 | 2 | 4,249 |
| Cu | 5000216 | 3,615 | 361,5 | 4 | 8,935 |
| Si | 9011998 | 5,4309 | 543,09 | 8 | 2,329 |
| C, kim cương | 9011997 | 3,5670 | 356,70 | 8 | 3,516 |

Ai cũng mở được các tệp này trong Crystallography Open Database, theo các số trong bảng. Phần ghi chú của chương nêu nguồn của chúng.

Rutile không phải là khối lập phương. Hộp của nó có đáy vuông với $a = b$ và chiều cao $c$ ngắn hơn, nên $V = a^2c$. Ô mạng dạng này gọi là ô *bốn phương*.

Hãy nhìn sodium chloride và potassium chloride. K⁺ nặng hơn Na⁺, vậy mà potassium chloride lại là chất rắn nhẹ hơn. Ion to hơn làm hộp to hơn, và thể tích hộp là luỹ thừa bậc ba của cạnh. Chuyện này hay gặp, và bảng khối lượng mol không báo trước cho bạn.

## Khi hai bên không khớp {#sec:cub-do-not-agree}

Một phép thử chỉ đáng giá khi nó có thể cho kết quả xấu. Đây là ba chất rắn. Với mỗi chất, một người đã tính khối lượng riêng từ ô mạng và một người khác đã đo nó. Các số đo lấy từ Handbook of Mineralogy [@handbookcopper; @handbookrutile].

| Chất rắn | Từ ô mạng, g/cm³ | Đo được, g/cm³ | Ô mạng so với cái cân |
| ---------------- | ------------ | ------------ | ------------ |
| đồng | 8,94 | 8,95 | −0,2 % |
| rutile | 4,25 | 4,23 | +0,4 % |
| một oxide MO bịa ra | 6,02 | 5,78 | +4,2 % |

::: figure fig:cub-fails {fig=m2-01-the-solid-that-fails width=1}
Khối lượng riêng tính từ ô mạng chia cho số đo được. Đồng và rutile nằm trên vạch số 1. Oxide MO là bịa ra, và ô mạng của nó nặng quá bốn phần trăm.
:::

Đồng và rutile qua được. Với oxide kia thì có chỗ nào đó sai, và bây giờ bạn là thám tử. Có bốn kẻ khả nghi, và mỗi kẻ để lại một dấu vết riêng.

*Cạnh.* Trong khối lượng riêng có $a^3$. Nếu cạnh ngắn hơn 1 phần trăm thì khối lượng riêng lớn hơn 3 phần trăm. Một tệp từ tia X thường đúng đến vài phần vạn, nên cạnh lệch hơn 1 phần trăm có nghĩa là có nhầm lẫn, hoặc đó là một mẫu khác.

*Số đơn vị công thức.* Nếu bạn đếm 4 mà thật ra là 2 thì khối lượng riêng không lệch vài phần trăm. Nó lệch hai lần. Vậy với một ô mạng đơn giản, chỗ lệch nhỏ không bao giờ là do đếm sai.

*Mẩu vật trên cân.* Trong nó có thể có những lỗ nhỏ chứa không khí, hoặc có tạp chất. Khi ấy cái cân cho số quá nhỏ, và ô mạng không sai gì cả.

*Ô mạng không đầy.* Có thể cứ hai mươi ion thì thiếu một, chỗ này chỗ kia, không theo hình mẫu nào. Tia X nhìn hàng tỉ ô mạng cùng một lúc, nên chúng cho thấy trung bình của mọi ô và giấu đi chỗ trống. Cái cân thì không giấu.

Điều cuối cùng nghe như một lời bào chữa. Nhưng đó là chuyện có thật, và là chuyện quan trọng. Có một oxide của sắt mà tinh thể của nó lúc nào cũng thiếu một ít sắt, nên công thức không đúng hẳn là FeO. Bạn sẽ tìm ra các ion bị thiếu ở Chương 9 và Chương 10. Ở đó, một khối lượng riêng với ba chữ số tin được sẽ cho bạn biết nhiều hơn một bức hình.

::: check chk:from-the-cell-to-the-scale
1. Với oxide bịa ra kia, bạn sẽ kiểm tra kẻ nào trong bốn kẻ khả nghi trước, và kiểm tra thế nào?
2. Một tệp ghi cạnh dài hơn 0,1 phần trăm so với cạnh đúng. Khối lượng riêng lệch bao nhiêu?
3. Một bạn học sinh tính ra 1,08 g/cm³ cho muối. Rất có thể bạn ấy đã làm gì?
:::
