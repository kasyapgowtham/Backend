# ADA examples for Lift <UX type="downloadFile">

---

## ADA FIX (downloadFile) from app/src/Pages/Benefits/Claims/ViewAndMaintain/PaymentInformation/MaintainPaymentInformation/MaintainPaymentInformation.jsx
BEFORE:
```jsx
    renderTaxRates = () => {
        const taxRates = AppContext.model.getValue('taxRates') || [];
        return taxRates.map((taxRate, idx) => this.taxRatesUX(taxRate, idx));
    };

    correspondenceUX = (idx, row, index) => {
        return (
            <UX type="row" className="pl-0">
                <UX
                    type="button"
                    isIcon
                    fileExtension="pdf"
                    aria-Label="Download"
                    className="icon-primary cursor-pointer pl-0 focusIcon filedownload"
                    symbol="downloadIcon"
                    isNewPage
                    click={(fileTypeCode) => {
                        return this.openCorrespondence(fileTypeCode);
                    }}
                    fileTypeCode={row?.corrsID}></UX>
            </UX>
        );
    };
    statuscd = (type, rowData) => {
        if (rowData._1099gSeqNU === 0) {
            return <UX type="para" labelKey="original" ></UX>;
        } else {
```
AFTER (ADA compliant):
```jsx
    renderTaxRates = () => {
        const taxRates = AppContext.model.getValue('taxRates') || [];
        return taxRates.map((taxRate, idx) => this.taxRatesUX(taxRate, idx));
    };

    correspondenceUX = (idx, row, index) => {
        const handleDownload = async () => {
            const fileData = await this.openCorrespondence(row?.corrsID);
            await handleCorrespondenceDownload(fileData);
        };
        return (
            <div
                tabIndex="0"
                onClick={handleDownload}
                aria-label=""
                onKeyDown={(e) => {
                    if (e.key === 'Enter' || e.key === ' ') {
                        handleDownload();
                    }
                }}>
                <UX
                    id={`view_${row?.$id}`}
                    type="downloadFile"
                    tabIndex="-1"
                    isIcon
                    fileExtension="pdf"
                    className="icon-primary cursor-pointer pl-0"
                    symbol="downloadIcon"
                    isNewPage
                    getFileData={(fileTypeCode) => {
                        return this.openCorrespondence(fileTypeCode);
                    }}
                    fileTypeCode={row?.corrsID}></UX>
            </div>
        );
    };
    statuscd = (type, rowData) => {
        if (rowData._1099gSeqNU === 0) {
            return <UX type="para" labelKey="original" ></UX>;
        } else {
```

---

## ADA FIX (downloadFile) from app/src/Pages/Benefits/NonMonetary/Appeal/AppealCaseFolderClaimant/#index.root.jsx
BEFORE:
```jsx
            <UX type="row" className="pl-0">
                <UX
                    id={`viewreceived_${row.$id}`}
                    type="downloadFile"
                    isLabel
                    labelKey={row.docTitleNA}
                    ariaLabel={row.docTitleNA + ' ' + Util.getLabelValue('openstab')}
                    fileExtension="pdf"
                    isNewPage
                    getFileData={(fileTypeCode) => {
                        return generateCorres(fileTypeCode);
                    }}
                    fileTypeCode={row}></UX>
```
AFTER (ADA compliant):
```jsx
            <UX type="row" className="pl-0">
                <UX
                    id={`viewreceived_${row.$id}`}
                    type="downloadFile"
                    isLabel
                    labelKey={row.docTitleNA}
                    fileExtension="pdf"
                    isNewPage
                    getFileData={(fileTypeCode) => {
                        return generateCorres(fileTypeCode);
                    }}
                    fileTypeCode={row}></UX>
```

---

## ADA FIX (downloadFile) from app/src/Pages/Benefits/NonMonetary/Appeal/AppealCaseFolderClaimant/#index.root.jsx
BEFORE:
```jsx
            <UX type="row" className="pl-0">
                <UX
                    id={`viewreceived_${row.$id}`}
                    type="downloadFile"
                    isLabel
                    labelKey={row.docTitleNA}
                    fileExtension="pdf"
                    isNewPage
                    getFileData={(fileTypeCode) => {
                        return generateCorres(fileTypeCode);
                    }}
                    fileTypeCode={row}></UX>
```
AFTER (ADA compliant):
```jsx
            <UX type="row" className="pl-0">
                <UX
                    id={`viewreceived_${row.$id}`}
                    type="downloadFile"
                    isLabel
                    labelKey={row.docTitleNA}
                    ariaLabel={row.docTitleNA + ' ' + Util.getLabelValue('openstab')}
                    fileExtension="pdf"
                    isNewPage
                    getFileData={(fileTypeCode) => {
                        return generateCorres(fileTypeCode);
                    }}
                    fileTypeCode={row}></UX>
```