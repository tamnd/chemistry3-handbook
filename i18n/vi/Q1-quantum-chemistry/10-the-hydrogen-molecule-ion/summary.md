---
title: Tóm tắt
source: content/Q1-quantum-chemistry/10-the-hydrogen-molecule-ion/summary.md
source_hash: 654a391b
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai proton đẩy nhau ra xa, một electron nhẹ đi đến, và cả ba ở lại với nhau. @fig:ion-summary có cả chương trên một trang.

::: figure fig:ion-summary {fig=q1-10-summary-ion width=1}
Cả chương trong bốn hình: hai hàm cộng lại, điện tích đi vào giữa, hai khoản dọc theo khoảng cách, và một phỏng đoán bên cạnh đường cong chính xác.
:::

1. *Để hạt nhân đứng yên.* Electron nhanh hơn hai proton nhiều đến mức bạn có thể giải bài toán của nó khi hai proton bị đóng đinh. Mỗi khoảng cách một năng lượng, và chúng làm thành đường cong thế năng.
2. *Hai hàm đi vào, hai năng lượng đi ra.* Tổng đi xuống và hiệu đi lên, và hiệu đi lên nhiều hơn. Độ xen phủ $S$ nói hai hàm có chung bao nhiêu.
3. *Ba diện tích là đủ.* Từ $S$, $\alpha$ và $\beta$, ta được một liên kết 1,76 eV ở 131,9 pm mà không cần con số đo nào.
4. *Điện tích đi vào giữa và rời hai proton.* Đó là một phần nhỏ, 8 phần trăm của electron, và trên đường đi nó leo dốc.
5. *Năng lượng nào giảm là tuỳ khoảng cách.* Trên đường đi vào, đó là động năng. Ở chỗ tốt nhất, động năng cao hơn trong nguyên tử và thế năng thấp hơn.
6. *Dùng chung, co lại, định hình.* Việc dùng chung làm căn phòng của electron lớn hơn. Sau đó cả hai nguyên tử co lại một phần năm, và lực hút của hai proton giữ vai chính. Cuối cùng, mỗi nguyên tử nghiêng về phía nguyên tử kia.
7. *Định lí virial đúng với mọi phân tử ở khoảng cách tốt nhất của nó.* Vì thế nó không thể nói cái gì làm nên liên kết. Các chuyên gia đồng ý về các con số và vẫn tranh luận về câu chuyện.
8. *Với riêng phân tử này, ta biết đường cong chính xác:* 105,7 pm và 2,79 eV. Khi có kích thước đúng và một cách để nghiêng, phỏng đoán của chúng ta chỉ còn cách độ sâu ấy hai phần trăm.

## Các công thức và giới hạn của chúng

Khoảng cách tính bằng bohr và năng lượng tính bằng hartree.

| Công thức | Ở đâu | Khi nào thì đúng |
| ------------------------------ | -------------- | ------------------------------ |
| $S = \mathrm{e}^{-R}\left(1 + R + \frac{R^2}{3}\right)$ | @der:ion-overlap | cả hai hàm là hàm của nguyên tử hydrogen, với kích thước của chính nó |
| $E_\pm = \dfrac{\alpha \pm \beta}{1 \pm S}$ | @law:ion-lcao | hai hàm như nhau ở hai hạt nhân như nhau |
| tỉ số giữa phần lên và phần xuống $= \dfrac{1 + S}{1 - S}$ | @rem:ion-antibonding | như trên; tính từ $\alpha$ |
| $E(\zeta) = \zeta^2E_\mathrm{k} + \zeta E_\mathrm{p}$ ở $R/\zeta$ | @ex:ion-let-them-shrink | cả hình vẽ co lại, cả hàm lẫn khoảng cách |
| $E_\mathrm{k} = -E - R\,\dfrac{\mathrm{d}E}{\mathrm{d}R}$ | @der:ion-virial | hàm là chính xác, hoặc nó được phép tìm kích thước tốt nhất của mình |
| $E_\mathrm{k} = -E$, $E_\mathrm{p} = 2E$ | @law:ion-virial | đường cong nằm ngang: ở điểm thấp nhất hoặc ở rất xa |

## Những con số nên nhớ

| Cái gì | Giá trị |
| ---------------------------------------- | -------------------------- |
| độ dài và độ sâu của $\ce{H2+}$, chính xác | 105,7 pm; 2,79 eV |
| cái giá phải trả để làm vỡ nó, từ trạng thái thấp nhất | 2,65 eV |
| độ dài và độ sâu từ hai hàm giữ nguyên | 131,9 pm; 1,76 eV |
| độ xen phủ của hai nguyên tử hydrogen ở 2 bohr | 0,586 |
| động năng ở chỗ tốt nhất, so với 0,5 trong nguyên tử | 0,603 hartree |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $R$ | khoảng cách giữa hai hạt nhân, bohr | @sec:ion-fast-and-slow |
| $E(R)$ | năng lượng của electron cùng với lực đẩy của hai hạt nhân, hartree | @sec:ion-one-curve |
| $\phi_\mathrm{A}$, $\phi_\mathrm{B}$ | hàm của một nguyên tử ở A hoặc ở B | @sec:ion-add-and-subtract |
| $\psi_+$, $\psi_-$ | tổng và hiệu, đã chuẩn hoá | @sec:ion-add-and-subtract |
| $S$ | độ xen phủ, không có đơn vị | @sec:ion-three-areas |
| $\alpha$ | năng lượng của một electron chỉ ở với một trong hai nguyên tử, hartree | @sec:ion-three-areas |
| $\beta$ | năng lượng thuộc về tích của hai hàm, hartree | @sec:ion-three-areas |
| $\zeta$ | kích thước của một hàm: $\mathrm{e}^{-\zeta r}$; lớn hơn nghĩa là hẹp hơn, không có đơn vị | @sec:ion-three-steps |
| $E_\mathrm{k}$, $E_\mathrm{p}$ | động năng; thế năng cùng với lực đẩy của hai hạt nhân, hartree | @sec:ion-two-costs |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và chờ một ngày. Nếu có câu nào bạn không nhớ ra, mục ghi trong ngoặc sẽ giúp bạn.

1. Khi đóng đinh các hạt nhân, bạn bỏ qua điều gì, và với $\ce{H2+}$ thì sai số lớn bao nhiêu? (@sec:ion-one-curve)
2. Vì sao một nguyên tử hydrogen giữ nguyên lại đẩy một proton ra? (@sec:ion-three-areas)
3. Điện tích đi vào giữa thì đến từ những chỗ nào? (@sec:ion-count-the-charge)
4. Hãy kể liên kết trong ba bước, và nói ở mỗi bước năng lượng nào giảm. (@sec:ion-three-steps)
5. Vì sao định lí virial không phân xử được cuộc tranh luận về nguyên nhân của liên kết? (@sec:ion-two-stories)
6. Phỏng đoán đầu tiên có hai lỗi nào, và điều gì sửa được mỗi lỗi? (@sec:ion-what-is-missing)
