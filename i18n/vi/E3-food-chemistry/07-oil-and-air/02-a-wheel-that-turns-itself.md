---
title: Bánh xe tự quay
source: content/E3-food-chemistry/07-oil-and-air/02-a-wheel-that-turns-itself.md
source_hash: 6fc50c16
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã gặp bánh xe này rồi. Trong O1, một gốc carbon gặp oxygen, trở thành gốc peroxyl, lấy một nguyên tử hydrogen của phân tử bên cạnh và để lại một gốc carbon (@sec:rad-oxygen). Đó là một vòng quay. Một nghìn vòng quay thì trông ra sao, và ai đẩy bánh xe lần đầu tiên?

## Khởi đầu, quay, dừng {#sec:oil-start-turn-stop}

Hãy viết $\ce{RH}$ cho một mạch acid béo có một nguyên tử hydrogen được giữ lỏng. Cả phản ứng có ba loại bước.

*Khởi đầu.* Một thứ gì đó lấy đi một nguyên tử hydrogen và để lại $\ce{R^.}$. Đó có thể là ánh sáng, một lượng kim loại rất nhỏ, hoặc một peroxide cũ bị vỡ. Chúng ta viết $R_\mathrm{i}$ cho tốc độ khởi đầu. Nó đếm số gốc tự do mới trong mỗi lít trong mỗi giây. Trong dầu tươi, nó rất nhỏ.

*Vòng quay.* Đây là hai bước lặp lại:
$$ \begin{aligned} &\ce{R^. + O2 -> ROO^.} && \text{nhanh} \\ &\ce{ROO^. + RH -> ROOH + R^.} && \text{chậm} \end{aligned} $$

*Dừng.* Hai gốc peroxyl gặp nhau, và không còn gì có electron đơn lẻ:
$$ \ce{2 ROO^.} \longrightarrow \text{sản phẩm không có electron đơn lẻ}. $$

::: figure fig:oil-wheel {fig=e3-07-wheel-of-the-chain width=1 interactive=wheel-of-the-chain}
Bánh xe. Mũi tên có nửa đầu nhọn dời một electron. Oxygen và $\ce{RH}$ đi vào, một hydroperoxide đi ra, và gốc tự do lại có mặt.
:::

Hãy đưa ngón tay theo @fig:oil-wheel một vòng, rồi đếm. Một $\ce{O2}$ đã đi vào và một $\ce{RH}$ đã đi vào. Một $\ce{ROOH}$ đã đi ra. Gốc tự do bắt đầu vòng quay đã trở lại, trên một phân tử dầu khác. Vậy mỗi gốc tự do vào dầu không làm hỏng một phân tử. Cứ mỗi vòng quay nó làm hỏng một phân tử, cho đến khi nó gặp một gốc tự do khác.

Bước thứ nhất nhanh đến mức nó không quyết định nhịp chung. Trong dầu có không khí, một gốc carbon tìm được oxygen của mình trong chưa đến một phần triệu giây. Vậy gần như mọi gốc tự do mà bạn tìm thấy trong dầu ở bất cứ lúc nào đều là $\ce{ROO^.}$. Bánh xe chờ ở bước thứ hai, nơi phải kéo một nguyên tử hydrogen ra.

## Bao nhiêu vòng quay? {#sec:oil-how-many-turns}

Số vòng quay cho mỗi lần khởi đầu là *độ dài dây chuyền* (@def:whl-chain-length). Đừng lẫn nó với độ dài của acid béo. Với dầu không có gì bảo vệ, ta tính được nó. Gọi $k_\mathrm{p}$ là hằng số tốc độ của bước chậm và $2k_\mathrm{t}$ là hằng số tốc độ của bước dừng. Khi số gốc tự do mất đi bằng số được làm ra thì $R_\mathrm{i} = 2k_\mathrm{t}[\ce{ROO^.}]^2$ (@def:nev-steady-state). Vậy
$$ [\ce{ROO^.}] = \sqrt{\frac{R_\mathrm{i}}{2k_\mathrm{t}}}, \qquad \text{tốc độ quay} = k_\mathrm{p}[\ce{RH}]\sqrt{\frac{R_\mathrm{i}}{2k_\mathrm{t}}}. $$ {#eq:oil-free-wheel}

::: example ex:oil-turns (Bao nhiêu vòng trước khi hai gốc gặp nhau?)
**Một thứ dầu mẫu không có gì bảo vệ.** *Một lít dầu hướng dương có khoảng 2,15 mol linoleic acid. Hãy lấy các hằng số tốc độ của methyl linoleate ở 30 °C, $k_\mathrm{p} = 62$ và $2k_\mathrm{t} = 8{,}8 \times 10^6$ L/(mol s) [@baschieri2021], và $R_\mathrm{i} = \qty{2e-9}{mol/(L s)}$. Mỗi gốc tự do cho bao nhiêu vòng quay? Mất bao lâu thì một trong một trăm linoleic acid thành hydroperoxide?*

*Lời giải.* Các gốc tự do ổn định ở
$$ [\ce{ROO^.}] = \sqrt{\frac{2 \times 10^{-9}}{\qty{8.8}{} \times 10^{6}}} = \qty{1.5e-8}{mol/L}. $$
Các vòng quay làm ra $62 \times 2{,}15 \times 1{,}5 \times 10^{-8} = \qty{2.0e-6}{mol}$ hydroperoxide trong mỗi lít trong mỗi giây. Con số này gấp $2{,}0 \times 10^{-6}/(2 \times 10^{-9}) = 1000$ lần số lần khởi đầu. Vậy mỗi gốc tự do cho khoảng 1000 vòng quay.

Một phần trăm của 2,15 mol/L là 0,0215 mol/L. Việc này mất $0{,}0215/(2{,}0 \times 10^{-6}) = \qty{10700}{s}$, tức 3 giờ.

*Kiểm tra.* Nếu không có dây chuyền, một lần khởi đầu làm hỏng một phân tử, và cùng mức hư hại ấy sẽ mất 3000 giờ, tức bốn tháng. Ba giờ nhanh hơn nhiều so với một chai dầu trong bếp. Như vậy là phải. Dầu mẫu không có gì bảo vệ, và mọi chỗ của nó đều chạm không khí. Một tốc độ mà không ai thấy trong bếp cho bạn biết rằng dầu thật có một thứ ở trong nó giữ bánh xe lại.
:::

::: figure fig:oil-one-start {fig=e3-07-one-start-many-products width=1}
Một gốc tự do và một hàng dài hydroperoxide. Dầu mẫu làm ra khoảng 1000 cho mỗi lần khởi đầu, và ở đây vẽ 24. Hình vẽ cho ý tưởng.
:::

Hãy nhìn dấu căn bậc hai trong @eq:oil-free-wheel. Nếu số lần khởi đầu tăng gấp đôi, bánh xe chỉ quay nhanh gấp 1,4 lần, vì nhiều gốc tự do hơn thì chúng cũng gặp nhau thường hơn. Dấu căn cũng tác động theo chiều ngược lại. Muốn giảm tốc độ xuống một phần mười, bạn phải giảm số lần khởi đầu xuống một phần trăm.

## Sản phẩm làm ra bánh xe mới {#sec:oil-more-wheels}

Cho đến giờ, một lần khởi đầu vẫn là một lần khởi đầu, và ngày nào tốc độ cũng như nhau. Nhưng dầu hỏng ngày càng nhanh. Hãy nhìn sản phẩm. Trong $\ce{ROOH}$, hai nguyên tử oxygen giữ nhau bằng một liên kết yếu (@def:sul-peroxide-bond). Muốn làm đứt nó cần khoảng 197 kJ/mol, còn một liên kết C−H cần 400 (@sec:rad-two-bottles). Ở nhiệt độ phòng, thỉnh thoảng một liên kết như thế bị đứt:
$$ \ce{RO-OH -> RO^. + ^.OH}. $$ {#eq:oil-peroxide-breaks}

::: figure fig:oil-peroxide-breaks {fig=e3-07-peroxide-breaks width=1}
Một hydroperoxide vỡ ở giữa. Mỗi nguyên tử oxygen giữ một electron. Cả hai mảnh đều là gốc tự do, và cả hai đều lấy được một nguyên tử hydrogen của một mạch dầu rồi khởi động một bánh xe.
:::

Một phân tử đủ đôi đã thành hai gốc tự do. Bánh xe đầu tiên làm ra hydroperoxide, một số hydroperoxide vỡ, và có thêm bánh xe, rồi những bánh xe này lại làm ra thêm hydroperoxide. Một phản ứng có sản phẩm làm chính nó nhanh lên gọi là tự xúc tác (@def:osc-autocatalysis). Đây là thứ mà mục trước nói đến: lúc đầu rất ít rồi tăng lên.

Trong bếp, việc này có thể mất bao lâu? Một nhóm ở Hà Lan giữ dầu hạt cải ở 20 °C trong những lọ kín, 1 mL dầu ở dưới 19 mL không khí, trong bóng tối [@boerkamp2025]. Dầu có vitamin E của chính nó, khoảng 1 mmol trong một kilôgam. Sau 580 ngày, hydroperoxide bắt đầu tăng nhanh hơn mức mà mô hình của nhóm dự đoán. Lúc ấy có khoảng 113 mmol hydroperoxide trong một kilôgam. Các tác giả nghĩ rằng khi nhiều như vậy, chúng tụ lại thành những cụm rất nhỏ, ở đó chúng gặp nhau thường hơn. Vậy ở ngày 580, dầu đã không còn tươi từ lâu, mà điều tệ nhất vẫn chưa đến.

::: pitfall pit:oil-what-is-used (Gốc tự do không phải là nhiên liệu)
Người ta dễ nghĩ rằng bánh xe dùng hết gốc tự do như dùng nhiên liệu. Không phải vậy. Mỗi vòng quay trả gốc tự do lại. Nhiên liệu là $\ce{RH}$ và $\ce{O2}$. Nếu bạn lấy oxygen đi, bánh xe đứng lại ngay. Nếu bạn lấy đi những gốc tự do đang có, lần khởi đầu sau lại đem gốc mới đến, và bánh xe quay tiếp.
:::

## Mùi từ đâu đến {#sec:oil-smell}

Hydroperoxide hầu như không có mùi. Mùi đến muộn hơn một bước. Khi gốc $\ce{RO^.}$ của @eq:oil-peroxide-breaks nằm ở giữa một mạch, nó có thể làm đứt mạch carbon ở ngay cạnh. Nguyên tử oxygen nhận lấy một liên kết đôi C=O, và mảnh ở một phía rời ra. Linoleic acid có 18 nguyên tử carbon, và một trong các hydroperoxide của nó có oxygen ở carbon 13. Nếu mạch đứt giữa carbon 12 và 13, mảnh rời ra có các nguyên tử carbon từ 13 đến 18. Đó là một aldehyde có sáu nguyên tử carbon, hexanal.

Các aldehyde nhỏ dễ bay hơi, và cái mũi nhận ra chúng ở lượng rất nhỏ. Với dầu ô liu, một nghiên cứu năm 2026 xếp chúng theo cỡ. Những aldehyde có từ bảy đến chín nguyên tử carbon đi cùng mùi ôi. Một số aldehyde có năm và sáu nguyên tử carbon lại thuộc về mùi tươi, xanh của dầu mới [@sordini2026]. Vậy một mình hexanal không chứng tỏ dầu đã cũ. Với quả hạch hay khoai tây lát chiên giòn, người ta thường dùng nó làm dấu hiệu, còn với dầu ô liu thì cần xem lại lần nữa.

Hãy nhìn lại cái chai của tháng Chín. Hồi tháng Năm, trong nó đã có hydroperoxide, mà không ai nhận ra. Cái mũi đến sau cùng.

::: check chk:a-wheel-that-turns-itself
1. @fig:oil-check-round cho thấy năm hạt ở bánh xe. Khi bánh xe quay, những hạt nào không bị dùng hết?
2. Hãy viết tổng của hai bước lặp lại. Các gốc tự do đã đi đâu?
3. Số lần khởi đầu tăng gấp bốn. Dầu không có gì bảo vệ nhận oxygen nhanh hơn bao nhiêu?
4. Vì sao một hydroperoxide bị vỡ cho hai bánh xe mới, chứ không phải một?
:::

::: figure fig:oil-check-round {fig=e3-07-check-what-goes-round width=1}
Cho câu 1 của phần tự kiểm tra. Năm hạt, từ A đến E, ở một bánh xe không ghi tên.
:::
