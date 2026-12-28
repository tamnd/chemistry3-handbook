---
title: Những ý nghĩ sai về các hình mẫu
source: content/M2-solid-state-chemistry/02-which-patterns-can-repeat/09-wrong-ideas-about-patterns.md
source_hash: 51302011
translator: agent:vi-2026-12
reviewed_by: ""
---

Có bốn ý nghĩ cứ trở đi trở lại, và ý nghĩ thứ nhất có mặt cả trong sách giáo khoa. Với mỗi ý nghĩ, chúng tôi nói vì sao nó nghe hợp lí. Một ý nghĩ nghe đã không hợp lí thì chẳng hại được ai.

::: misconception mis:rpt-cube (Các cạnh bằng nhau thì tinh thể thuộc hệ lập phương)
**Ý nghĩ ấy.** Ô mạng có $a=b=c$ và ba góc vuông, vậy tinh thể thuộc hệ lập phương.

**Vì sao nghe hợp lí.** Mọi tinh thể lập phương đều có ô mạng như thế. Trong những cuốn sách đầu tiên, ô lập phương nào cũng là một khối lập phương có nguyên tử ở các đỉnh, và ở đó thì câu ấy đúng.

**Sai ở đâu.** Câu nói đã bị đảo ngược. "Lập phương, nên các cạnh bằng nhau" thì đúng. "Các cạnh bằng nhau, nên lập phương" thì không (@fig:rpt-error-shape-is-symmetry). Điều quyết định là bốn trục bậc 3, mà một cái hộp rỗng thì lúc nào cũng có chúng. Hãy hỏi trong hộp có gì (@sec:rpt-cube-with-no-cube).

**Hãy tự thử.** Một ô mạng có ba góc vuông và ba cạnh khác nhau. Có thể là những hệ nào? Trực thoi, đơn tà và tam tà. Bốn hệ kia sẽ buộc hai cạnh phải bằng nhau.
:::

::: figure fig:rpt-error-shape-is-symmetry {fig=m2-02-error-shape-is-symmetry width=1}
Đường sai và đường đúng. Sai: từ cái hộp đến hệ. Đúng: từ các phép đến hệ, rồi đến cái hộp.
:::

::: misconception mis:rpt-mirror-on-the-grain (Mặt gương trong tinh thể là mặt gương trên hạt)
**Ý nghĩ ấy.** Tôi nhìn một hạt đường. Nếu không thấy mặt gương nào trên hạt thì nhóm của nó không có mặt gương.

**Vì sao nghe hợp lí.** Một hạt cho thấy trật tự bên trong. Điều ấy đúng, và các mặt phẳng từ đó mà ra.

**Sai ở đâu.** Hạt chỉ cho thấy các *hướng* của hình mẫu chứ không cho thấy các phép đẩy. Nửa cạnh ngắn hơn một phần triệu milimét. Vậy trên hạt, mặt trượt trông như mặt gương, và trục xoắn trông như trục quay. Hạt cũng có thể lớn lên méo mó: mặt này to, mặt cặp với nó lại nhỏ. Tính đối xứng của hạt là một gợi ý về lớp tinh thể, và không bao giờ là nhóm (@sec:rpt-glide).

**Hãy tự thử.** Một tinh thể thuộc nhóm $P2_1/c$. Hạt đẹp nhất của nó cho thấy được tính đối xứng nào? $2/m$: một trục với một mặt gương vuông góc.
:::

::: misconception mis:rpt-measured (Con số 230 là do đo mà có)
**Ý nghĩ ấy.** Đến nay người ta đã tìm thấy 230 nhóm. Một ngày nào đó sẽ có người tìm ra nhóm thứ 231.

**Vì sao nghe hợp lí.** Với các nguyên tố và các hành tinh thì chuyện đã như thế.

**Sai ở đâu.** Các nhóm đã được đếm trước khi có ai nhìn thấy bên trong một tinh thể. Các danh sách có từ năm 1891, còn ảnh tia X đầu tiên của tinh thể có từ năm 1912 (@sec:brg-the-set-up-of-1912). Con số ấy suy ra từ mấy chữ "một hình mẫu lặp lại theo ba hướng", cũng như năm khối đều suy ra từ chữ "đều". Tinh thể mới chỉ có thể tự xếp mình vào danh sách.

**Hãy tự thử.** Có tinh thể nào không hợp với nhóm nào trong 230 nhóm không? Chỉ khi nó không lặp lại. Khi ấy nó không phải là một tinh thể có ô mạng (@sec:rpt-quasi).
:::

::: misconception mis:rpt-quasi (Giả tinh thể đã phá vỡ chứng minh)
**Ý nghĩ ấy.** Các nhà toán học đã cấm phép quay bậc 5, và năm 1982 một mẩu kim loại vẫn cứ làm.

**Vì sao nghe hợp lí.** Đó là một câu chuyện hay, và quả thật lúc đầu nhiều người đã không tin phát hiện ấy.

**Sai ở đâu.** Chứng minh cấm phép quay bậc 5 *đi cùng* sự lặp lại. Các giả tinh thể đã bỏ sự lặp lại (@fig:rpt-order-without-repeat và @sec:rpt-quasi). Cái phải thay đổi là niềm tin rằng có trật tự thì lúc nào cũng có lặp lại.

**Hãy tự thử.** Có cái sàn phẳng nào lát kín bằng hình năm cạnh đều không? Không, và giả tinh thể không thay đổi được điều đó. Chúng dùng nhiều hơn một loại gạch.
:::
