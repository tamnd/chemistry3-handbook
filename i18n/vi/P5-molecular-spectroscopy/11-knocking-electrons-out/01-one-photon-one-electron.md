---
title: Một photon, một electron
source: content/P5-molecular-spectroscopy/11-knocking-electrons-out/01-one-photon-one-electron.md
source_hash: 137d410b
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn bỏ một đồng xu vào máy bán hàng, lấy một lon nước và nhận tiền trả lại. Nếu biết đồng xu và tiền trả lại, bạn biết cái giá. Bạn không cần nhìn nhãn.

Đó là toàn bộ ý tưởng của chương này. Đồng xu là một photon, lon nước là một electron, và tiền trả lại là chuyển động của electron sau khi nó đã ra đi.

## Tiền trả lại cho biết cái giá {#sec:pes-money}

Một ngọn đèn có helium ở trong phát ra ánh sáng có bước sóng 58,43 nm. Mỗi photon của nó có cùng một năng lượng, 21,218 eV. Ánh sáng gặp một chất khí loãng. Một phân tử nhận trọn một photon, và một electron bay ra. Phân tử trở thành một ion có một điện tích dương.

Năng lượng của photon đi đâu? Có ba chỗ. Một phần là cái giá để lấy electron ra. Phần thứ hai là chuyển động của electron tự do. Phần thứ ba có thể ở lại trong ion, khi ion bắt đầu dao động.

::: law law:pes-balance (Năng lượng của photon đi đâu) {evidence=lab:per-core-levels lean="none: một cân bằng năng lượng"}
Một photon giải phóng một electron khỏi một phân tử đang đứng yên ở trạng thái thấp nhất của nó. Khi ấy
$$ h\nu = E_\mathrm{i} + E_\mathrm{stay} + E_\mathrm{kin}. $$ {#eq:pes-balance}
Ở đây $E_\mathrm{i}$ là năng lượng ion hoá dẫn đến dao động thấp nhất của ion, $E_\mathrm{stay}$ (stay: ở lại) là năng lượng dao động ở lại trong ion, và $E_\mathrm{kin}$ là động năng của electron tự do.
:::

Đây là @law:per-photoelectron của P1 với thêm một số hạng. Một nguyên tử không có liên kết, nên không có gì trong nó dao động được. Một phân tử thì có.

Bạn không thấy được riêng $E_\mathrm{stay}$, vì máy đo chỉ đo $E_\mathrm{kin}$. Cái bạn tính được ngay là tổng của hai số hạng đầu, tức là phần năng lượng *thiếu* (missing) ở electron:

$$ E_\mathrm{missing} = h\nu - E_\mathrm{kin} = E_\mathrm{i} + E_\mathrm{stay}. $$ {#eq:pes-missing}

Một năng lượng thiếu như thế là vị trí của một vạch trong phổ. Người ta thường gọi nó là năng lượng liên kết của electron.

::: example ex:pes-nitrogen (Ba vận tốc từ nitơ)
Ánh sáng 21,218 eV rọi vào nitơ. Ba vạch mạnh có các electron với 5,64; 4,52 và 2,47 eV. Ba electron ấy tốn bao nhiêu?

*Ước đoán.* Photon có khoảng 21 eV, và electron nhanh nhất mang theo khoảng 6. Vậy cái giá đầu tiên là khoảng 15 eV, và cái giá cuối cùng gần 19 eV.

*Lời giải.*
$$ \qty{21.218}{} - \qty{5.64}{} = \qty{15.58}{}, \qquad \qty{21.218}{} - \qty{4.52}{} = \qty{16.70}{}, \qquad \qty{21.218}{} - \qty{2.47}{} = \qty{18.75}{} \quad\text{(tất cả tính bằng eV)}. $$

*Kiểm tra.* Con số đầu tiên là năng lượng ion hoá của nitơ trong các bảng, 15,581 eV [@linstrom2026]. Hai con số kia là độ cao của hai trạng thái nữa của ion, mà người ta biết từ ánh sáng ion phát ra [@huberherzberg2026].

*Nếu chất khí không có tên thì sao?* Khi ấy ba cái giá sẽ là một dấu vân tay. Không chất khí nào khác của chương này có đúng ba con số ấy.
:::

Hãy nhìn thứ tự thêm một lần. Electron có 5,64 eV là electron *nhanh nhất*, và cái giá của nó là *thấp nhất*. Nó đã bị giữ yếu nhất. Tiền trả lại nhiều nghĩa là lon nước rẻ.

## Một cái máy chọn vận tốc {#sec:pes-machine}

Làm sao bạn biết một electron bay nhanh bao nhiêu? Bạn bẻ cong đường đi của nó.

::: figure fig:pes-machine {fig=p5-11-electron-machine width=1}
Các phần của máy đo, không đúng tỉ lệ. Đèn rọi vào chất khí. Các electron bay ra, và một cái khe cho một chùm hẹp đi vào khoảng giữa hai bản cong. Electron quá chậm đập vào bản trong, và electron quá nhanh đập vào bản ngoài. Chỉ một vận tốc đi vòng được đến bộ đếm. Các bơm giữ cho bên trong gần như trống rỗng.
:::

Hai bản mang điện tích, và chúng kéo electron khi nó đi qua. Một electron chậm bị bẻ cong nhiều, và một electron nhanh bị bẻ cong ít. Với mỗi mức điện tích đã đặt, chỉ một vận tốc đi hết khúc cong và vào được bộ đếm. Hãy đổi điện tích từng bậc và đếm. Danh sách các số đếm là phổ.

Bên trong gần như trống rỗng vì hai lí do. Một electron đập vào một phân tử trên đường đi thì mất năng lượng, và khi ấy tiền trả lại của nó nói sai về cái giá. Còn không khí thì nuốt hết ánh sáng của ngọn đèn này, nên đèn và chất khí ở chung một khoang kín.

Trang này nói cho bạn biết cái máy hoạt động thế nào. Đó là máy cho một phòng thí nghiệm có người được huấn luyện, và không bộ phận nào của nó dành cho cái bàn ở nhà. Ánh sáng 58 nm làm hại mắt và da, và không cửa sổ nào để nó lọt ra khỏi máy.

::: example ex:pes-how-fast (Thế là nhanh bao nhiêu?)
Một electron có 5,64 eV bay nhanh bao nhiêu?

*Ước đoán.* Một electronvôn ứng với một electron bay khoảng 600 km/s. Năng lượng lớn lên theo bình phương của vận tốc, nên năng lượng gấp sáu lần là vận tốc gấp khoảng 2,4 lần, vào khoảng 1400 km/s.

*Lời giải.* Từ $E_\mathrm{kin} = \tfrac12m_\mathrm{e}v^2$ suy ra
$$ v = \sqrt{\frac{2 \times \qty{5.64}{} \times \qty{1.602e-19}{J}}{\qty{9.109e-31}{kg}}} = \qty{1.41e6}{m/s} = 1410\ \text{km/s}. $$

*Kiểm tra.* Đó là nửa phần trăm vận tốc ánh sáng, nên công thức không có thuyết tương đối là đủ tốt.

*Nếu đó là nhóm chậm nhất thì sao?* Với 2,47 eV, vận tốc là 930 km/s. Một electron của nhóm thứ ba cần thời gian gấp rưỡi cho cùng một quãng đường.
:::

Năm 1905, Einstein đã dùng chính cân bằng này cho ánh sáng rơi lên một kim loại, và P1 đã kể chuyện ấy trong Chương 5. Với các chất khí, phải đợi đến những năm 1960. Ở Leningrad, một nhóm có F. I. Vilesov đã đo năng lượng của những electron như thế vào năm 1961. Ở London, trong những năm sau đó, D. W. Turner chế tạo một máy đo với đèn helium, và các phổ của ông có cả các vạch của dao động [@wikipediaups2026].

## Đồng xu kia {#sec:pes-other-coin}

Làm sao bạn biết 15,58 eV thuộc về nitơ chứ không thuộc về ngọn đèn? Hãy trả bằng một đồng xu khác.

::: figure fig:pes-slide-the-photon {fig=p5-11-slide-the-photon width=1 interactive=slide-the-photon}
Ba photon và cùng một phân tử. Mũi tên của photon dài ra, và phần ở trên đường nét đứt lớn lên theo nó. Phần ở dưới đường ấy, tức cái giá, ở yên. Tính từ các cái giá của nitơ.
:::

::: check chk:pes-other-lamp
Một ngọn đèn thứ hai có các photon 40,81 eV. Bây giờ ba nhóm của nitơ nằm ở đâu trên một trục $E_\mathrm{kin}$? Và ở đâu trên một trục của năng lượng thiếu?
:::

## Hãy đọc trục trước đã {#sec:pes-axis}

Đây là chỗ mà phần lớn các lỗi trong chương này có thể bắt đầu. Một phổ quang electron in ra có thể có hai loại trục, và hai loại ấy chạy ngược nhau. Ở đâu $E_\mathrm{kin}$ lớn thì ở đó năng lượng thiếu nhỏ. Nhiều sách còn để năng lượng thiếu tăng về phía *trái*, để các electron nhanh đứng ở bên phải. Trong chương này, năng lượng thiếu tăng về bên phải, và mỗi trục đều mang tên của mình.

Một lối đi an toàn qua mọi hình như thế có ba bước.

1. Đọc tên của trục. Đó là động năng hay năng lượng thiếu?
2. Tìm đầu có các electron bị giữ *yếu nhất*: động năng lớn, năng lượng thiếu nhỏ.
3. Giao dải đầu tiên ở đầu này cho orbital cao nhất. Rồi đi tiếp từ đó.

::: check chk:pes-axis
@fig:pes-check-axis có một phổ của argon (agon) mà trục không có tên, chỉ có các con số. Ngọn đèn có các photon 21,22 eV. Đại lượng nào nằm trên trục? Các electron bị giữ yếu ở đầu nào?
:::

::: figure fig:pes-check-axis {fig=p5-11-check-label-the-axis width=1}
Cho @chk:pes-axis. Hai vạch của argon, vẽ phỏng. Các vị trí được tính từ các cái giá 15,76 và 15,94 eV [@kramida2024], và các độ cao được vẽ theo tỉ lệ 2 trên 1.
:::

Bạn đã được gì? Bạn lật được hình này trong đầu, và kiểm tra được nó bằng một con số mà bạn biết. Trong mục tiếp theo, các vạch không còn đứng một mình nữa.
