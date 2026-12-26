---
title: Bảy ý sai về spin và Pauli
source: content/Q1-quantum-chemistry/06-spin-and-pauli/08-wrong-about-spin.md
source_hash: 122b40c9
translator: agent:vi-2026-12
reviewed_by: ""
---

Mũi tên, cặp và quay: các từ của chương này đến từ những thứ bạn sờ được, và từ nào cũng sai ở một chỗ nào đó. Ở mỗi khung, hãy dừng lại sau câu hỏi và trả lời rồi mới đọc tiếp.

::: misconception mis:spi-turning-ball (Electron không phải là một quả bóng nhỏ đang quay)
Một người bạn vẽ hai spin thành hai quả bóng, một quả quay sang trái và một quả quay sang phải. Bạn nói gì?

Hãy hỏi chúng quay nhanh đến đâu. Một quả bóng to bằng proton sẽ cần hơn 500 lần tốc độ ánh sáng (@ex:orb-spinning-ball). Rồi hãy hỏi điều gì xảy ra sau trọn một vòng. Quả bóng thì trở lại như cũ, còn trạng thái của một spin thì đã đổi dấu (@sec:spi-two-numbers). Bức tranh này rất hay gặp. Trong một nghiên cứu dùng truyện kể và hình vẽ, các nhóm sinh viên vẽ spin như thể các electron chuyển động theo những hướng khác nhau, và trong hình vẽ cuối cùng họ vẫn vẽ như thế [@aquilina2024]. "Lên" và "xuống" là hai câu trả lời cho một câu hỏi, không hơn (@fig:spi-error-spin-turns).
:::

::: figure fig:spi-error-spin-turns {fig=q1-06-error-spin-turns width=0.9}
Bức tranh sai và điều đúng. Bên trái, bị gạch chéo: hai quả bóng đang quay. Bên phải: câu hỏi của một nam châm và hai câu trả lời.
:::

::: misconception mis:spi-first-is-up (Một electron đơn độc không nhất thiết phải lên)
Hydrogen có một electron. Spin của nó có phải là lên không?

Nó có thể là lên, là xuống, hoặc bất cứ thứ gì ở giữa theo hướng của bạn. Trong các hình vẽ, mũi tên đầu tiên chỉ lên trên là do thói quen. Trong một bài kiểm tra về ba electron ở 2p, cả 36 sinh viên đều vẽ các mũi tên chỉ lên trên và cho rằng mỗi electron ấy *phải* có $m_s = +\tfrac12$ [@nugroho2023]. Tấm kính ở @sec:two-spots-on-a-plate cho thấy hai vệt, chứ không phải một.
:::

::: misconception mis:spi-pairs-attract (Các spin ngược nhau không hút nhau)
Hai electron có spin ngược nhau ở chung một orbital. Chúng có bám lấy nhau như hai nam châm không?

Chúng có cùng điện tích âm, và chúng đẩy nhau ra. Khi cả hai electron của helium ở trong một orbital, lực đẩy này có giá gần 29 eV. Lực hút giữa hai nam châm tí hon như thế sẽ nhỏ hơn một phần nghìn eV rất nhiều. Một cặp hình thành *dù* hai electron đẩy nhau, vì cả hai đều muốn cùng một orbital rẻ và cái dấu cho phép hai electron ở trong đó (@sec:spi-who-lowers, @fig:spi-error-opposite-spins-attract).
:::

::: figure fig:spi-error-opposite-spins-attract {fig=q1-06-error-opposite-spins-attract width=0.9}
Bức tranh sai: hai nam châm bám lấy nhau. Bên cạnh là điều xảy ra trong orbital: mỗi electron bị hút về hạt nhân, và hai electron đẩy nhau.
:::

::: misconception mis:spi-pauli-force (Nguyên lí Pauli không phải là một lực)
Lực nào đẩy hai electron cùng spin ra xa nhau?

Không có lực nào có công thức chứa một khoảng cách. Hàm bằng không ở nơi chúng sẽ gặp nhau. Tắt điện tích đi, và lỗ trống vẫn còn đó (@fig:spi-error-hole-from-charge). Năng lượng bạn phải trả khi ép hai đám mây đầy vào nhau là năng lượng chuyển động: một số electron phải vào những trạng thái cong nhiều hơn (@sec:spi-stone).
:::

::: figure fig:spi-error-hole-from-charge {fig=q1-06-error-hole-from-charge width=0.95}
Đường cong của electron thứ hai khi điện tích đã tắt. Electron thứ nhất được giữ ở $0{,}3L$. Ý sai nói rằng đường cong nằm ngang. Bên phải: tính ra, cho hai spin giống nhau.
:::

::: misconception mis:spi-same-place-only (Cái dấu không chỉ có tác dụng trong một orbital)
Hai electron cùng spin ở hai orbital *khác nhau*. Nguyên lí Pauli có còn quan trọng với chúng không?

Có. Chúng được phép ở đó, và quanh mỗi electron vẫn có lỗ trống (@sec:spi-hold-one). Vì thế triplet của helium khác với singlet, dù cả hai đều có một electron trong 1s và một electron trong 2s.
:::

::: misconception mis:spi-triplet-less-push (Triplet không nằm thấp hơn vì ít lực đẩy hơn)
"Các spin giống nhau giữ các electron ở xa nhau hơn, nên chúng đẩy nhau ít hơn, và triplet nằm thấp hơn." Với helium, phần nào của câu này sai?

Phần giữa. Trong triplet, lực đẩy lớn hơn chừng 0,5 eV. Lực hút của hạt nhân hạ nó xuống chừng 2,1 eV, và chuyển động thì đắt thêm 0,8 eV (@sec:spi-who-lowers).
:::

::: misconception mis:spi-which-is-which (Electron 1 không ở trong 1s)
Có một định thức Slater viết cho lithium. Electron 1 ở trong orbital nào?

Câu hỏi này không có câu trả lời. Các số 1, 2, 3 là tên của các hàng, và mỗi hàng đi qua tất cả các cột. Bạn nói được rằng 1s↑, 1s↓ và 2s↑ đã *có electron*. Bạn không nói được đó là electron nào (@sec:spi-what-it-promises).
:::

Với bốn ý cuối và với ý về cặp nam châm, chúng tôi đã tìm một nghiên cứu và không tìm được. Đó là những lỗi mà mũi tên, ô vuông và những lời giải thích ngắn dễ gây ra.
