# ADA examples for Lift <UX type="button">

---

## ADA FIX (button) from app/src/Pages/SearchBenefitPaymentRefund/#index.root.jsx
BEFORE:
```jsx
                            ariadescribedby="resetannoucmenetid"
                        />
                        <UX
                            type="para"
                            className="sr-only"
                            id="resetannoucmenetid"
                            aria-Live="assertive"
                            aria-atomic="true"
                        />
                        <UX
                            type="button"
                            readOnly={false}
```
AFTER (ADA compliant):
```jsx
                            ariadescribedby="resetannoucmenetid"
                        />
                        <UX
                            type="para"
                            className="sr-only"
                            id="resetannoucmenetid"
                            // eslint-disable-next-line jsx-a11y/aria-props
                            aria-Live="assertive"
                            aria-atomic="true"
                        />
                        <UX
                            type="button"
                            readOnly={false}
```

---

## ADA FIX (button) from app/src/Pages/AppealReqInfo/#index.root.jsx
BEFORE:
```jsx
                type="hyperLink"
                click={(e) => {
                    e.preventDefault();
                    viewFile(index);
                }}
                ariaDescribedby="openstabid"
                ariaLabel={Util.getLabelValue('view') + ' ' + row.fileName}>
                {Util.getLabelValue('view')}
            </UX>
        );
    };

    const deleteFileTemplate = (col, row, index) => {
        return (
            <UX
                id={`deleteFileButton_${row.documentId}`}
                symbol="far fa-trash-alt"
                className="individualForm icon-primary cursor-pointer deletebutton"
                useAriaTag="true"
                arialabel={Util.getLabelValue('delete') + ' ' + row.fileName}
                type="button"
                click={() => { deleteFileIndex(index); }}>
            </UX>
        );
    }
```
AFTER (ADA compliant):
```jsx
                type="hyperLink"
                click={(e) => {
                    e.preventDefault();
                    viewFile(index);
                }}
                ariaDescribedby="openstabid"
                ariaLabel={Util.getLabelValue('view') + ' ' + row.fileName}
                arialabel={Util.getLabelValue('view') + ' ' + row.fileName}>
                {Util.getLabelValue('view')}
            </UX>
        );
    };

    const deleteFileTemplate = (col, row, index) => {
        return (
            <UX
                id={`deleteFileButton_${row.documentId}`}
                symbol="far fa-trash-alt"
                className="individualForm icon-primary cursor-pointer deletebutton"
                useAriaTag="true"
                ariaLabel={Util.getLabelValue('delete') + ' ' + row.fileName}
                arialabel={Util.getLabelValue('delete') + ' ' + row.fileName}
                type="button"
                click={() => { deleteFileIndex(index); }}>
            </UX>
        );
    }
```

---

## ADA FIX (button) from app/src/Pages/Advocacy/AdvocacyInvoice/Index.jsx
BEFORE:
```jsx
    };
    const NotesDelete = (index, row) => {
        return (
            <UX
                id={`delete_${row.$id}`}
                symbol="far fa-trash-alt"
                    className="icon-primary cursor-pointer deletebutton"
                    type="button"
                    tabIndex="0"
                    arialabel={Util.getLabelValue('DeleteNoteAria') + ' ' + row.createUser}
                click={() => {
                    deleteNote(row);
                }}></UX>
        );
    };

```
AFTER (ADA compliant):
```jsx
    };
    const NotesDelete = (index, row) => {
        return (
            <UX
                id={`delete_${row.$id}`}
                symbol="far fa-trash-alt"
                className="icon-primary cursor-pointer deletebutton"
                type="button"
                tabIndex="0"
                arialabel={Util.getLabelValue('DeleteNoteAria') + ' ' + row.createUser}
                click={() => {
                    deleteNote(row);
                }}></UX>
        );
    };

```

---

## ADA FIX (button) from app/src/Pages/Bam/GenerateCorespondence/Index.jsx
BEFORE:
```jsx
                                submit(true, data);
                            }}></CustomFormIo>
                    </UX>
                </UX>
                <UX type="row" className="col-sm-12 ux-row-center">
                    <UX type="modal" isOpen={AppContext.model.getValue('Generatecorres.Employers')}
                        requestClose={closeEmployerModal}>
                        <UX type="row" className="border-bottom bam-dialog-header modal-close">
                            <UX type="column" className="bam-dialog-title">
                                <UX type="header" header-size="2" labelKey="employerlbl"></UX>
                            </UX>
                            <UX
                                type="button"
                                readOnly={false}
                                preIconClass="far fa-2x fa-times-circle"
                                className="justify-content-center pr-3 bam-dialog-close"
```
AFTER (ADA compliant):
```jsx
                                submit(true, data);
                            }}></CustomFormIo>
                    </UX>
                </UX>
                <UX type="row" className="col-sm-12 ux-row-center">
                    <UX type="modal" isOpen={AppContext.model.getValue('Generatecorres.Employers')}
                        requestClose={closeEmployerModal}
                        ariaLabelledBy="bam-employer-dialog-title">
                        <UX type="row" className="border-bottom bam-dialog-header modal-close">
                            <UX type="column" className="bam-dialog-title">
                                <UX
                                    id="bam-employer-dialog-title"
                                    type="header"
                                    header-size="1"
                                    labelKey="employerlbl"
                                ></UX>
                            </UX>
                            <UX
                                type="button"
                                readOnly={false}
                                preIconClass="far fa-2x fa-times-circle"
                                className="justify-content-center pr-3 bam-dialog-close"
```

---

## ADA FIX (button) from app/src/Pages/RTAAContinuedClaim/TAATrainingCertification/#index.root.jsx
BEFORE:
```jsx
            <UX
                id={`deleteFileButton_${row.rowId}`}
                type="button"
                useAriaTag="true"
                symbol="far fa-trash-alt"
                className="individualForm icon-primary cursor-pointer deletebutton"
                click={() => {
                    deleteFile(index);
                }}
                arialabel={`${Util.getLabelValue('delete')} ${row.fileName}`}
            />
        );
    };
    return (
        <UX type="section" sectionType="div">
            <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
            <UX type="card" body-class="align-items-stretch">
                <UX type="row" className="col-xl-12 justify-content-center">
                    <UX type="column" className="pl-0 ux-col-xs12">
                        <UX type="header" size="1" className="ml-4" labelKey="traincert"></UX>
                        <UX type="row" className="ml-4">
                            <UX type="column">
```
AFTER (ADA compliant):
```jsx
            <UX
                id={`deleteFileButton_${row.rowId}`}
                type="button"
                useAriaTag="true"
                symbol="far fa-trash-alt"
                className="individualForm icon-primary cursor-pointer deletebutton"
                click={(e) => deleteFile(row.rowId, e)}
                arialabel={`${Util.getLabelValue('delete')} ${row.fileName}`}
            />
        );
    };
    return (
        <UX type="section" sectionType="div">
            <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
            <UX
                type="section"
                sectionType="div"
                className="sr-only"
                role="status"
                aria-live="assertive"
                aria-atomic="true"
            >
                {AppContext.model.getValue('taaTraining.srStatusMessage')}
            </UX>
            <UX type="card" body-class="align-items-stretch">
                <UX type="row" className="col-xl-12 justify-content-center">
                    <UX type="column" className="pl-0 ux-col-xs12">
                        <UX type="header" size="1" className="ml-4" labelKey="traincert"></UX>
                        <UX type="row" className="ml-4">
                            <UX type="column">
```

---

## ADA FIX (button) from app/src/Pages/ProtestMonetary/MonetaryProtestRequest/#index.root.jsx
BEFORE:
```jsx
    const gotoPrevious = () => {
        Navigate.goBack();
    };
    const getActionTemplate = (index, row) => {
        return (
            <UX
                type="button"
                className="cursor-pointer deletebutton ml-3 col-md-4 ml-xl-5 bold pb-3"
                arialabel={Util.getLabelValue('delete') + ' ' + row.fileName}
                click={() => {
                    deleteDocument(row, index);
                }}>
            </UX>
        );
    };
    const deleteDocument = (row, index) => {
        const para = document.createElement('span');
        para.setAttribute('class', 'sr-only');
        para.id = 'deletefileindex' + { index };
        para.innerText = Util.getLabelValue('deleteSuccess');
        para.setAttribute("aria-live", "assertive");
```
AFTER (ADA compliant):
```jsx
    const gotoPrevious = () => {
        Navigate.goBack();
    };
    const getActionTemplate = (index, row) => {
        return (
            <UX
                id={`deleteFileButton_${row.documentId}`}
                type="button"
                className="cursor-pointer deletebutton ml-3 col-md-4 ml-xl-5 bold pb-3"
                arialabel={Util.getLabelValue('delete') + ' ' + row.fileName}
                click={() => {
                    deleteDocument(row, index);
                }}>
            </UX>
        );
    };
    const focusElement = (elementId) => {
        const elementContainer = document.getElementById(elementId);
        const focusTarget =
            elementContainer?.querySelector('button, [role="button"], input, a, [tabindex]') ||
            elementContainer;

        if (focusTarget && typeof focusTarget.focus === 'function') {
            focusTarget.focus();
            return true;
        }

        return false;
    };
    const focusUploadButton = () => {
        focusElement('uploadFileDocument_button') || focusElement('uploadFileDocument');
    };
    const focusDeleteButton = (documentId) => {
        if (!documentId) {
            focusUploadButton();
            return;
        }

        if (!focusElement(`deleteFileButton_${documentId}`)) {
            focusUploadButton();
        }
    };
    const deleteDocument = (row, index) => {
        const para = document.createElement('span');
        para.setAttribute('class', 'sr-only');
        para.id = 'deletefileindex' + { index };
        para.innerText = Util.getLabelValue('deleteSuccess');
        para.setAttribute("aria-live", "assertive");
```

---

## ADA FIX (button) from app/src/Pages/Advocacy/AdvocacyInvoice/Index.jsx
BEFORE:
```jsx
    };

    const NotesEdit = (index, row) => (
        <UX
            id={`edit_${row.$id}`}
            symbol="editIcon"
            className="icon-primary cursor-pointer"
            type="icon"
            tabIndex="0"
            hyperlink="true"
            ariaLabel={Util.getLabelValue('EditNoteAria') + ' ' + row.createUser}
            role="button"
            click={() => {
                showUpdateNotes(row);
            }}></UX>
    );

    const deleteNote = async (notes) => {
```
AFTER (ADA compliant):
```jsx
    };

    const NotesEdit = (index, row) => (
        <UX
            id={`edit_${row.$id}`}
            symbol="editIcon"
            className="icon-primary cursor-pointer editbutton ml-3"
            type="button"
            tabIndex="0"
            hyperlink="true"
            arialabel={Util.getLabelValue('EditNoteAria') + ' ' + row.createUser}
            click={() => {
                showUpdateNotes(row);
            }}></UX>
    );

    const deleteNote = async (notes) => {
```

---

## ADA FIX (button) from app/src/Pages/PUA/PUAWageInformation/#Index.root.jsx
BEFORE:
```jsx
                                <UX type="section" sectionType="span">
                                    <UX mode="default" type="badge" className="file-upload-badge">
                                        {selectedFile.name}
                                        <UX
                                            className="p-0 m-0"
                                            type="button"
                                            arialabel={`Remove file ${selectedFile.name}`}
                                            click={() => {
                                                ResetFile();
                                            }}
                                        >
                                            <Icon
                                                symbol="fa fa-crosshairs"
```
AFTER (ADA compliant):
```jsx
                                <UX type="section" sectionType="span">
                                    <UX mode="default" type="badge" className="file-upload-badge">
                                        {selectedFile.name}
                                        <UX
                                            className="p-0 m-0"
                                            type="button"
                                            id="resetbutton"
                                            ariaLabel={Util.getLabelValue('removefile') + ' ' + AppContext.model.getValue('uploadDocument.fileUpload[0].name') + ' ' + rawFileSizeToKB(AppContext.model.getValue('uploadDocument.fileUpload[0].size.raw'))}
                                            click={() => {
                                                ResetFile();
                                            }}
                                        >
                                            <Icon
                                                symbol="fa fa-crosshairs"
```

---

## ADA FIX (button) from app/src/Pages/Bam/SummaryOfInvestigation/#Index.root.jsx
BEFORE:
```jsx
                            'Completed' || AppContext.model.getValue('isAuditClosed')
                        }
                        categoryList="categoryList"
                        minFileSize={0} />
                </UX>
                <UX type="column" className="col-md-2">
                    <UX
                        type="button"
                        mode="secondary"
                        className="mt-0"
                        labelKey="attach"
                        click={addnewInvestigation}
                        disabled={
                            AppContext.model.getValue('uploadDocumentFile.fileUpload') ===
                            undefined ||
                            AppContext.model.getValue('uploadDocumentFile.fileUpload').length <=
                            0 ||
                            AppContext.model.getValue('AuditWorkItemViewModel[0].StatusCd') ===
```
AFTER (ADA compliant):
```jsx
                            'Completed' || AppContext.model.getValue('isAuditClosed')
                        }
                        categoryList="categoryList"
                        minFileSize={0} />
                </UX>
                <UX type="column" className="col-md-2">

                    <UX
                        type="button"
                        mode="secondary"
                        className="mt-0"
                        labelKey="attach"
                        ariaLabel={`${Util.getLabelValue('attach')} - ${Util.getLabelValue('uploadfiletable')}`}
                        click={addnewInvestigation}//uploadfiletable
                        disabled={
                            AppContext.model.getValue('uploadDocumentFile.fileUpload') ===
                            undefined ||
                            AppContext.model.getValue('uploadDocumentFile.fileUpload').length <=
                            0 ||
                            AppContext.model.getValue('AuditWorkItemViewModel[0].StatusCd') ===
```

---

## ADA FIX (button) from app/src/Pages/RTAA/DataPrivacy/Index.jsx
BEFORE:
```jsx
                                        <UX
                                            type="button"
                                            readOnly={false}
                                            mode="link"
                                            className="modal-close-btn data-privacy-modal-close"
                                            ariaLabel={closeButtonAriaLabel}
                                            aria-label={closeButtonAriaLabel}
                                            click={() => closeDataPrivacyModal()}
                                        >
                                            <span className="sr-only">{closeButtonAriaLabel}</span>
                                            <UX type="icon" className="fa fa-times" aria-hidden="true"></UX>
                                        </UX>
                                    </UX>
                                    <UX type="lineBreak"></UX>
                                    <UX type="row">
                                        <UX type="column">
                                            <UX type="para" id="dataPrivacyDialogDesc1" labelKey="dataprivauthtextone"></UX>
```
AFTER (ADA compliant):
```jsx
                                        <UX
                                            type="button"
                                            readOnly={false}
                                            mode="link"
                                            className="modal-close-btn data-privacy-modal-close"
                                            ariaLabel={closeButtonAriaLabel}
                                            arialabel={closeButtonAriaLabel}
                                            aria-label={closeButtonAriaLabel}
                                            click={() => closeDataPrivacyModal()}
                                        >
                                            <span className="sr-only">{closeButtonAriaLabel}</span>
                                            <span className="fa fa-times" aria-hidden="true"></span>
                                        </UX>
                                    </UX>
                                    <UX type="lineBreak"></UX>
                                    <UX type="row">
                                        <UX type="column">
                                            <UX type="para" id="dataPrivacyDialogDesc1" labelKey="dataprivauthtextone"></UX>
```

---

## ADA FIX (button) from app/src/Pages/RTAA/DataPrivacy/Index.jsx
BEFORE:
```jsx
                                        </UX>
                                        <UX
                                            type="button"
                                            readOnly={false}
                                            mode="link"
                                            className="modal-close-btn data-privacy-modal-close"
                                            click={() => closeDataPrivacyModal()}
                                          >
                                            <span className="sr-only">{Util.getLabelValue('closebtn')}</span>
                                            <UX type="icon" className="fa fa-times"></UX>
                                        </UX>
                                    </UX>
                                    <UX type="lineBreak"></UX>
                                    <UX type="row">
                                        <UX type="column">
                                            <UX type="para" id="dataPrivacyDialogDesc1" labelKey="dataprivauthtextone"></UX>
```
AFTER (ADA compliant):
```jsx
                                        </UX>
                                        <UX
                                            type="button"
                                            readOnly={false}
                                            mode="link"
                                            className="modal-close-btn data-privacy-modal-close"
                                            ariaLabel={closeButtonAriaLabel}
                                            aria-label={closeButtonAriaLabel}
                                            click={() => closeDataPrivacyModal()}
                                        >
                                            <span className="sr-only">{closeButtonAriaLabel}</span>
                                            <UX type="icon" className="fa fa-times" aria-hidden="true"></UX>
                                        </UX>
                                    </UX>
                                    <UX type="lineBreak"></UX>
                                    <UX type="row">
                                        <UX type="column">
                                            <UX type="para" id="dataPrivacyDialogDesc1" labelKey="dataprivauthtextone"></UX>
```

---

## ADA FIX (button) from app/src/Pages/RTAA/DataPrivacy/Index.jsx
BEFORE:
```jsx
                                        <UX
                                            type="button"
                                            readOnly={false}
                                            mode="link"
                                            className="modal-close-btn data-privacy-modal-close"
                                            click={() => closeDataPrivacyModal()}
                                            aria-label={Util.getLabelValue('closebtn')}
                                            ariaLabelText={Util.getLabelValue('closebtn')}
                                            title={Util.getLabelValue('closebtn')}>
                                            <span className="sr-only">{Util.getLabelValue('closebtn')}</span>
                                            <UX type="icon" className="fa fa-times"></UX>
                                        </UX>
                                    </UX>
                                    <UX type="lineBreak"></UX>
                                    <UX type="row">
```
AFTER (ADA compliant):
```jsx
                                        <UX
                                            type="button"
                                            readOnly={false}
                                            mode="link"
                                            className="modal-close-btn data-privacy-modal-close"
                                            click={() => closeDataPrivacyModal()}
                                          >
                                            <span className="sr-only">{Util.getLabelValue('closebtn')}</span>
                                            <UX type="icon" className="fa fa-times"></UX>
                                        </UX>
                                    </UX>
                                    <UX type="lineBreak"></UX>
                                    <UX type="row">
```

---

## ADA FIX (button) from app/src/Pages/Correspondence/ManageCorrespondence/#index.root.jsx
BEFORE:
```jsx
                                        className="secondary-button"
                                        labelKey="reset"
                                        click={() => {
                                            ResetCorrSearch();
                                        }}
                                        ariadescribedby="resetannoucmenetid"></UX>
                                    <UX type="para" className="sr-only" aria-hidden="true" id="resetannoucmenetid" aria-Live="assertive" aria-atomic="true"></UX>
                                    <UX
                                        id="workflowsearchid"
                                        type="button"
                                        readOnly={false}
                                        mode="primary"
                                        className="primary-button"
```
AFTER (ADA compliant):
```jsx
                                        className="secondary-button"
                                        labelKey="reset"
                                        click={() => {
                                            ResetCorrSearch();
                                        }}
                                        ariadescribedby="resetannoucmenetid"></UX>
                                    <UX
                                        type="para"
                                        className="sr-only"
                                        id="resetannoucmenetid"
                                        aria-live="assertive"
                                        aria-atomic="true"></UX>
                                    <UX
                                        type="para"
                                        className="sr-only"
                                        id="corrLiveRegion"
                                        role="status"
                                        aria-live="polite"
                                        aria-atomic="true"></UX>
                                    <UX
                                        id="workflowsearchid"
                                        type="button"
                                        readOnly={false}
                                        mode="primary"
                                        className="primary-button"
```

---

## ADA FIX (button) from app/src/Pages/RTAA/DataPrivacy/Index.jsx
BEFORE:
```jsx
                                        <UX
                                            type="button"
                                            readOnly={false}
                                            mode="link"
                                            className="modal-close-btn data-privacy-modal-close"
                                            click={() => closeDataPrivacyModal()}
                                            aria-label={Util.getLabelValue('close')}
                                            ariaLabelText={Util.getLabelValue('close')}
                                            title={Util.getLabelValue('close')}>
                                            <UX type="icon" className="fa fa-times"></UX>
                                        </UX>
                                    </UX>
                                    <UX type="lineBreak"></UX>
                                    <UX type="row">
                                        <UX type="column">
```
AFTER (ADA compliant):
```jsx
                                        <UX
                                            type="button"
                                            readOnly={false}
                                            mode="link"
                                            className="modal-close-btn data-privacy-modal-close"
                                            click={() => closeDataPrivacyModal()}
                                            aria-label={Util.getLabelValue('closebtn')}
                                            ariaLabelText={Util.getLabelValue('closebtn')}
                                            title={Util.getLabelValue('closebtn')}>
                                            <span className="sr-only">{Util.getLabelValue('closebtn')}</span>
                                            <UX type="icon" className="fa fa-times"></UX>
                                        </UX>
                                    </UX>
                                    <UX type="lineBreak"></UX>
                                    <UX type="row">
                                        <UX type="column">
```

---

## ADA FIX (button) from app/src/Pages/RTAA/DataPrivacy/Index.jsx
BEFORE:
```jsx
                                        <UX
                                            type="button"
                                            readOnly={false}
                                            mode="link"
                                            className="modal-close-btn data-privacy-modal-close"
                                            click={() => closeDataPrivacyModal()}
                                            aria-label="Close button"
                                            ariaLabelText="Close button"
                                            title="Close button">
                                            <UX type="icon" className="fa fa-times"></UX>
                                        </UX>
                                    </UX>
                                    <UX type="lineBreak"></UX>
                                    <UX type="row">
                                        <UX type="column">
```
AFTER (ADA compliant):
```jsx
                                        <UX
                                            type="button"
                                            readOnly={false}
                                            mode="link"
                                            className="modal-close-btn data-privacy-modal-close"
                                            click={() => closeDataPrivacyModal()}
                                            aria-label={Util.getLabelValue('close')}
                                            ariaLabelText={Util.getLabelValue('close')}
                                            title={Util.getLabelValue('close')}>
                                            <UX type="icon" className="fa fa-times"></UX>
                                        </UX>
                                    </UX>
                                    <UX type="lineBreak"></UX>
                                    <UX type="row">
                                        <UX type="column">
```

---

## ADA FIX (button) from app/src/Pages/CrossMatches/WageDetailCrossMatch/#Index.root.jsx
BEFORE:
```jsx
                                        type="button"
                                        className="mr-2"
                                        labelKey="reset"
                                        readOnly={false}
                                        click={resetSearchField}
                                        ariadescribedby="resetannoucmenetid"></UX>
                                    <UX type="para" className="sr-only" aria-hidden="true" id="resetannoucmenetid" aria-Live="assertive" aria-atomic="true"></UX>
                                </UX>
                            </UX>
                        </UX>
                    </UX>
                    <UX type="row" className="w-100">
                        <UX
```
AFTER (ADA compliant):
```jsx
                                        type="button"
                                        className="mr-2"
                                        labelKey="reset"
                                        readOnly={false}
                                        click={resetSearchField}
                                        ariadescribedby="resetannoucmenetid"></UX>
                                    <UX type="para" className="sr-only" id="resetannoucmenetid" aria-live="assertive" aria-atomic="true"></UX>
                                    <UX type="para" className="sr-only" id="sr-status-message" role="status" aria-live="polite" aria-atomic="true"></UX>
                                </UX>
                            </UX>
                        </UX>
                    </UX>
                    <UX type="row" className="w-100">
                        <UX
```

---

## ADA FIX (button) from app/src/Pages/Index.jsx
BEFORE:
```jsx
                                username: AppContext.model.getValue('username'),
                            },
                        })
                    }>
                </UX>
            </UX>
            <Timepicker
                model={`contactusschedulelist[test].enableTime`}
                ariaLabel={'Wed'}
                defaultValue={enableDateobj}
                timeSteps={{ minutes: 1 }}
                required="true"
            ></Timepicker>
            <ModalError
                errorType="error"
                showIf={AppContext.model.getValue('isModalError')}
                closeButtonIcon="fa fa-times fa-2x">
                {AppContext.model.getValue('modalErrorMsgs')}
            </ModalError>
            <UX
                type='templateEditor'
                className="richtexteditor-border"
                templateText={AppContext.model.getValue('templateTxt')}
                appContextModel='generatedText'></UX>
            <UX type="section" sectionType="span" showIf={!Lift.AppConfig.AuthenticationByPass || (Lift.AppConfig.AuthenticationByPass && !AuthBypass)}>
                <UX type="header" labelKey="ufactshdr" showIf={showLogin}></UX>
                <UX
                    type="button"
                    mode="primary"
                    showIf={showLogin}
```
AFTER (ADA compliant):
```jsx
                                username: AppContext.model.getValue('username'),
                            },
                        })
                    }>
                </UX>
            </UX>
            <UX type="section" sectionType="span" showIf={!Lift.AppConfig.AuthenticationByPass || (Lift.AppConfig.AuthenticationByPass && !AuthBypass)}>
                <UX type="header" labelKey="ufactshdr" showIf={showLogin}></UX>
                <UX
                    type="button"
                    mode="primary"
                    showIf={showLogin}
```

---

## ADA FIX (button) from app/src/Pages/Revenue/BenefitChargeActivities/ExternalClaimantSearch/Index.jsx
BEFORE:
```jsx
                                labelKey="searchbtn"
                                click={handleSearch}></UX>
                            <UX
                                type="button"
                                mode="primary"
                                labelKey="resetbtn"
                                click={searchReset}
                                ariadescribedby="resetannoucmenetid"></UX>
                            <UX type="para" className="sr-only" aria-hidden="true" id="resetannoucmenetid" aria-Live="assertive" aria-atomic="true"></UX>
                        </UX>
                    </UX>
                </UX>

                <UX type="row" className="ux-row-center">
                    <UX type="column">
```
AFTER (ADA compliant):
```jsx
                                labelKey="searchbtn"
                                click={handleSearch}></UX>
                            <UX
                                type="button"
                                mode="primary"
                                labelKey="resetbtn"
                                click={searchReset}></UX>
                        </UX>
                    </UX>
                </UX>

                <UX type="row" className="ux-row-center">
                    <UX type="column">
```

---

## ADA FIX (button) from app/src/Pages/Index.jsx
BEFORE:
```jsx
                                username: AppContext.model.getValue('username'),
                            },
                        })
                    }>
                </UX>
            </UX>
            <UX type="section" sectionType="span" showIf={!Lift.AppConfig.AuthenticationByPass || (Lift.AppConfig.AuthenticationByPass && !AuthBypass)}>
                <UX type="header" labelKey="ufactshdr" showIf={showLogin}></UX>
                <UX
                    type="button"
                    mode="primary"
                    showIf={showLogin}
```
AFTER (ADA compliant):
```jsx
                                username: AppContext.model.getValue('username'),
                            },
                        })
                    }>
                </UX>
            </UX>
            <Timepicker
                model={`contactusschedulelist[test].enableTime`}
                ariaLabel={'Wed'}
                defaultValue={enableDateobj}
                timeSteps={{ minutes: 1 }}
                required="true"
            ></Timepicker>
            <ModalError
                errorType="error"
                showIf={AppContext.model.getValue('isModalError')}
                closeButtonIcon="fa fa-times fa-2x">
                {AppContext.model.getValue('modalErrorMsgs')}
            </ModalError>
            <UX
                type='templateEditor'
                className="richtexteditor-border"
                templateText={AppContext.model.getValue('templateTxt')}
                appContextModel='generatedText'></UX>
            <UX type="section" sectionType="span" showIf={!Lift.AppConfig.AuthenticationByPass || (Lift.AppConfig.AuthenticationByPass && !AuthBypass)}>
                <UX type="header" labelKey="ufactshdr" showIf={showLogin}></UX>
                <UX
                    type="button"
                    mode="primary"
                    showIf={showLogin}
```

---

## ADA FIX (button) from app/src/Pages/Benefits/NonMonetary/AppealConfirmation/#index.root.jsx
BEFORE:
```jsx
            }
        } finally {
            AppContext.model.setValue('showSpinner', false);
        }
    };

    return (
        <UX
            type="page" readOnlyMode={SecureComponent()}
            ref-table-list="ADDITIONAL_PREFERRED_LANGUAGES_FOR_APPEAL,PREFERRED_LANGUAGES,YESNO,ADDITIONAL_PREFERRED_LANGUAGES">
            <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
            <UX type="card">
```
AFTER (ADA compliant):
```jsx
            }
        } finally {
            AppContext.model.setValue('showSpinner', false);
        }
    };

    const RepRowDelete = (_index, row) => {
        return (
            <UX
                id={`delete_${row.id}`}
                name="test"
                arialabel={Util.getLabelValue('removehdr') + " " + row.partyNA + " " + row.partyLastNA + " " + Util.getLabelValue('deleteattorneyarialabel1') + " " + Util.getLabelValue('firmnamehdr') + " " + row.firmNA ?? Util.getLabelValue('notavailble') + " " + Util.getLabelValue('deleteattorneyarialabel2') + " " + Util.getLabelValue('additionalrepresentationhdr') + " " + Util.getLabelValue('deleteattorneyarialabel3')}
                className="icon-primary cursor-pointer deletebutton ml-3"
                useAriaTag="true"
                tabIndex="0"
                type="button"
                symbol="far fa-trash-alt"
                click={() => {
                    deleteNote(row);
                }}></UX>
        );
    };
    const deleteNote = (row) => {
        AppContext.model.setValue('showSpinner', true);
        let rowData = [...AppContext.model.getValue('additionalRepDetails')];
        rowData = rowData.filter((x) => x.id !== row.id);
        AppContext.model.setValue('additionalRepDetails', rowData);
        AppContext.model.setValue('showSpinner', false);
    };

    return (
        <UX
            type="page" readOnlyMode={SecureComponent()}
            ref-table-list="ADDITIONAL_PREFERRED_LANGUAGES_FOR_APPEAL,PREFERRED_LANGUAGES,YESNO,ADDITIONAL_PREFERRED_LANGUAGES">
            <UX type="customspinner" loading={AppContext.model.getValue('showSpinner')}></UX>
            <UX type="card">
```

---

## ADA FIX (button) from app/src/Pages/Benefits/Monetary/InsideClaimInquiry/#index.root.jsx
BEFORE:
```jsx
                                    <UX
                                        type="button"
                                        className="primary-button"
                                        mode="primary"
                                        click={addEmployer}
                                        labelKey="addemployer"
                                        ariadescribedby="addemployerannoucmenetid"
                                    />
                                    <UX type="para" className="sr-only" id="addemployerannoucmenetid" aria-Live="assertive" aria-atomic="true"></UX>
                                </UX>
                            </UX>
                        </UX>
                        <UX
                            type="row"
                            className="ux-row-center"
```
AFTER (ADA compliant):
```jsx
                                    <UX
                                        type="button"
                                        className="primary-button"
                                        mode="primary"
                                        click={addEmployer}
                                        labelKey="addemployer"
                                    />
                                </UX>
                            </UX>
                        </UX>
                        <UX
                            type="row"
                            className="ux-row-center"
```

---

## ADA FIX (button) from app/src/Pages/Benefits/Monetary/ProtestMonetary/MonetaryProtestRequest/#index.root.jsx
BEFORE:
```jsx
        return (
            <UX
                type="button"
                className="cursor-pointer deletebutton ml-3 col-md-4 ml-xl-5 bold pb-3"
                arialabel={Util.getLabelValue('delete') + ' ' + row.fileName}
                click={() => {
                    deleteDocument(row);
                }}>
            </UX>
        );
    };
    const deleteDocument = (row) => {
        const businessDocuments = AppContext.model.getValue('businessDocuments');
        const demodoc = AppContext.model.getValue('protestRequest.upload');
        if (businessDocuments.length === 1 && demodoc.length === 1) {
            AppContext.model.setValue('businessDocuments', []);
            AppContext.model.setValue('protestRequest.upload', []);
            focusUploadButton();
            return;
        }
        const filterDocument = businessDocuments.filter(
            (document) => document.documentId !== row.documentId,
        );
        const validIndex = new Set(filterDocument.map(obj => obj.documentId));
```
AFTER (ADA compliant):
```jsx
        return (
            <UX
                type="button"
                className="cursor-pointer deletebutton ml-3 col-md-4 ml-xl-5 bold pb-3"
                arialabel={Util.getLabelValue('delete') + ' ' + row.fileName}
                click={() => {
                    deleteDocument(row, index);
                }}>
            </UX>
        );
    };
    const deleteDocument = (row, index) => {
        const para = document.createElement('span');
        para.setAttribute('class', 'sr-only');
        para.id = 'deletefileindex' + { index };
        para.innerText = Util.getLabelValue('deleteSuccess');
        para.setAttribute("aria-live", "assertive");
        para.setAttribute("role", "alert");
        document.querySelector('body').prepend(para);

        const businessDocuments = AppContext.model.getValue('businessDocuments');
        const demodoc = AppContext.model.getValue('protestRequest.upload');
        if (businessDocuments.length === 1 && demodoc.length === 1) {
            AppContext.model.setValue('businessDocuments', []);
            AppContext.model.setValue('protestRequest.upload', []);
            return;
        }
        const filterDocument = businessDocuments.filter(
            (document) => document.documentId !== row.documentId,
        );
        const validIndex = new Set(filterDocument.map(obj => obj.documentId));
```

---

## ADA FIX (button) from app/src/Pages/Benefits/Monetary/ProtestMonetary/MonetaryProtestRequest/#index.root.jsx
BEFORE:
```jsx
        return (
            <UX
                type="button"
                className="cursor-pointer deletebutton ml-3 col-md-4 ml-xl-5 bold pb-3"
                arialabel={Util.getLabelValue('delete') + ' ' + row.fileName}
                click={() => {
                    deleteDocument(row, index);
                }}>
            </UX>
        );
    };
    const deleteDocument = (row, index) => {
        const para = document.createElement('span');
        para.setAttribute('class', 'sr-only');
        para.id = 'deletefileindex' + { index };
        para.innerText = Util.getLabelValue('deleteSuccess');
        para.setAttribute("aria-live", "assertive");
        para.setAttribute("role", "alert");
        document.querySelector('body').prepend(para);

        const businessDocuments = AppContext.model.getValue('businessDocuments');
        const demodoc = AppContext.model.getValue('protestRequest.upload');
        if (businessDocuments.length === 1 && demodoc.length === 1) {
            AppContext.model.setValue('businessDocuments', []);
            AppContext.model.setValue('protestRequest.upload', []);
            return;
        }
        const filterDocument = businessDocuments.filter(
            (document) => document.documentId !== row.documentId,
        );
        const validIndex = new Set(filterDocument.map(obj => obj.documentId));
```
AFTER (ADA compliant):
```jsx
        return (
            <UX
                type="button"
                className="cursor-pointer deletebutton ml-3 col-md-4 ml-xl-5 bold pb-3"
                arialabel={Util.getLabelValue('delete') + ' ' + row.fileName}
                click={() => {
                    deleteDocument(row);
                }}>
            </UX>
        );
    };
    const deleteDocument = (row) => {
        const businessDocuments = AppContext.model.getValue('businessDocuments');
        const demodoc = AppContext.model.getValue('protestRequest.upload');
        if (businessDocuments.length === 1 && demodoc.length === 1) {
            AppContext.model.setValue('businessDocuments', []);
            AppContext.model.setValue('protestRequest.upload', []);
            focusUploadButton();
            return;
        }
        const filterDocument = businessDocuments.filter(
            (document) => document.documentId !== row.documentId,
        );
        const validIndex = new Set(filterDocument.map(obj => obj.documentId));
```

---

## ADA FIX (button) from app/src/Pages/Benefits/Monetary/InsideClaimInquiry/#index.root.jsx
BEFORE:
```jsx
                                    <UX
                                        type="button"
                                        mode="secondary"
                                        className="secondary-button"
                                        click={reset}
                                        labelKey="reset"
                                        ariadescribedby="resetannoucmenetid"
                                        showIf={AppContext.model.getValue('isShowAddCalReset')}
                                    />
                                    <UX type="para" className="sr-only" id="resetannoucmenetid" aria-Live="assertive" aria-atomic="true"></UX>
                                </UX>
                            </UX>
                        </UX>
                    </UX>
                </UX>
            </UX>
```
AFTER (ADA compliant):
```jsx
                                    <UX
                                        type="button"
                                        mode="secondary"
                                        className="secondary-button"
                                        click={reset}
                                        labelKey="reset"
                                        showIf={AppContext.model.getValue('isShowAddCalReset')}
                                    />
                                </UX>
                            </UX>
                        </UX>
                    </UX>
                </UX>
            </UX>
```

---

## ADA FIX (button) from app/src/Pages/Benefits/Claims/ViewAndMaintain/TRA/AddExtenuatingDetails/#index.root.jsx
BEFORE:
```jsx
                            labelSubstituteText={labelErrors.translate('Notes1')}
                            errormessages={{
                                required: 'common_mandatory_validation',
                                AllowAlphanumericForName: 'invalidvalidation',
                            }}
                            model="extenuatingDetailsViewModel.noteText">
                                <span id ="Notes1-error" role ="alert" className="sr-only" aria-live="assertive">{Util.getLabelValue('arialblNotes1')}</span>
                        </UX>
                    </UX>
                </UX>
                <UX type="row">
                    <UX groupAlign="center" type="buttonGroup">
                        <UX
                            type="button"
                            mode="secondary"
                            click={() => {
                                addExtenuatingDetailsPrevious();
                            }}
                            labelKey="previous"></UX>
                        <UX
```
AFTER (ADA compliant):
```jsx
                            labelSubstituteText={labelErrors.translate('Notes1')}
                            errormessages={{
                                required: 'common_mandatory_validation',
                                AllowAlphanumericForName: 'invalidvalidation',
                            }}
                            model="extenuatingDetailsViewModel.noteText">
                            <span id="Notes1-error" role="alert" className="sr-only" aria-live="assertive">{Util.getLabelValue('arialblNotes1')}</span>
                        </UX>
                    </UX>
                </UX>
                <UX type="row">
                    <UX groupAlign="center" type="buttonGroup">
                        <UX
                            type="button"
                            readOnly={false}
                            mode="secondary"
                            click={() => {
                                addExtenuatingDetailsPrevious();
                            }}
                            labelKey="previous"></UX>
                        <UX
```

---

## ADA FIX (button) from app/src/Pages/Benefits/Claims/ActivateNationalEmergency/ActivateExtnPua/#index.root.jsx
BEFORE:
```jsx
                        <UX groupAlign="right" type="buttonGroup">
                            <UX
                                type="button"
                                mode="secondary"
                                className="secondary-button"
                                labelKey="Previous"
                                click={() => {
                                    onPrevious();
                                }}></UX>
                            <UX
                                type="button"
                                mode="primary"
                                className="primary-button"
                                labelKey="nextlbl"
                                click={() => {
                                    onNext();
                                }}></UX>
                        </UX>
                    </UX>
                </UX>
```
AFTER (ADA compliant):
```jsx
                        <UX groupAlign="right" type="buttonGroup">
                            <UX
                                type="button"
                                mode="secondary"
                                className="secondary-button"
                                labelKey="Previous"
                                ariaLabel="Previous"
                                click={() => {
                                    onPrevious();
                                }}></UX>
                            <UX
                                type="button"
                                mode="primary"
                                className="primary-button"
                                labelKey="nextlbl"
                                ariaLabel="Next"
                                click={() => {
                                    onNext();
                                }}></UX>
                        </UX>
                    </UX>
                </UX>
```

---

## ADA FIX (button) from app/src/Pages/Benefits/Icon/Workflows/931RequestRequired/#index.root.jsx
BEFORE:
```jsx
                        bordered={false}
                        className="dtmb-table-compliant"
                    />
                </UX>
                <UX type="row" className="dtmb-content-spacing ml-3">
                    <UX type="label" labelKey="validationresponselbl" />
                    <span role="alert"  aria-live="assertive">
                    <UX type="label" labelKey={AppContext.model.getValue('validationMessage')} /> </span>
                </UX>
                <UX type="row" className="dtmb-compliant-checkbox ml-3">
                    <UX type="checkbox" labelKey="created931lbl" model="checkbox1"/>
                </UX>
                <UX type="row" className="dtmb-compliant-checkbox ml-3">
                    <UX type="checkbox" labelKey="createdfccclbl" model="checkbox2"/>
                </UX>
                <UX type="column">
                    <UX type="row">
                        <UX groupAlign="right" type="buttonGroup">
                            <UX type="button" mode="primary" labelKey="submitlbl" click={submit} className="primary-button"></UX>
                        </UX>
```
AFTER (ADA compliant):
```jsx
                        bordered={false}
                        className="dtmb-table-compliant"
                    />
                </UX>
                <UX type="row" className="dtmb-content-spacing ml-3">
                    <UX type="label" labelKey="validationresponselbl" />
                    <span role="alert" aria-live="assertive">
                        <UX type="label" labelKey={AppContext.model.getValue('validationMessage')} /> </span>
                </UX>
                <UX type="row" className="dtmb-compliant-checkbox ml-3">
                    <UX type="checkbox" labelKey="created931lbl" model="checkbox1" />
                </UX>
                <UX type="row" className="dtmb-compliant-checkbox ml-3">
                    <UX type="checkbox" labelKey="createdfccclbl" model="checkbox2" />
                </UX>
                <UX type="column">
                    <UX type="row">
                        <UX groupAlign="right" type="buttonGroup">
                            <UX type="button" mode="primary" labelKey="submitlbl" click={submit} className="primary-button"></UX>
                        </UX>
```

---

## ADA FIX (button) from app/src/Pages/Benefits/Claims/ViewAndMaintain/PaymentInformation/MaintainPaymentInformation/MaintainPaymentInformation.jsx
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

## ADA FIX (button) from app/src/Pages/Benefits/Claims/Bam/GenerateSample/#Index.root.jsx
BEFORE:
```jsx
                    <UX groupAlign="right" type="buttonGroup" className="button-group-right-aligned">
                        <UX
                            type="button"
                            mode="secondary"
                            labelKey="resetbtn"
                            className="secondary-button"
                            click={() => {
                                reset();
                            }}
                            ariadescribedby="resetannoucmenetid"></UX>
                        <UX type="para" className="sr-only" aria-hidden="true" id="resetannoucmenetid" aria-Live="assertive" aria-atomic="true"></UX>
                        <UX type="button" disabled={AppContext.model.getValue('enable')} mode="primary" className="primary-button" labelKey="submitbtn" click={submit}></UX>
                    </UX>
                </UX>
                <UX type="lineBreak"></UX>
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center dtmb-content-spacing">
                    <UX type="column">
```
AFTER (ADA compliant):
```jsx
                    <UX groupAlign="right" type="buttonGroup" className="button-group-right-aligned">
                        <UX
                            type="button"
                            mode="secondary"
                            labelKey="resetbtn"
                            className="secondary-button"
                            arialabel={ Util.getLabelValue('resetbtn') + ' ' + Util.getLabelValue('generatesamplelbl')}
                            click={() => {
                                reset(true);
                            }}></UX>
                        <UX type="button" disabled={AppContext.model.getValue('enable')} mode="primary" className="primary-button" labelKey="submitbtn" click={submit}></UX>
                    </UX>
                </UX>
                <UX type="lineBreak"></UX>
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center dtmb-content-spacing">
                    <UX type="column">
```

---

## ADA FIX (button) from app/src/Pages/Benefits/Correspondence/ManageCorrespondence/#index.root.jsx
BEFORE:
```jsx
                                        type="button"
                                        mode="secondary"
                                        className="secondary-button"
                                        labelKey="reset"
                                        click={() => {
                                            ResetCorrSearch();
                                        }}></UX>
                                    <UX
                                        type="button"
                                        mode="primary"
                                        className="primary-button"
                                        buttonType="submit"
                                        labelKey="search"></UX>
                                </UX>
```
AFTER (ADA compliant):
```jsx
                                        type="button"
                                        mode="secondary"
                                        className="secondary-button"
                                        labelKey="reset"
                                        click={() => {
                                            ResetCorrSearch();
                                        }}
                                        ariadescribedby="resetannoucmenetid"></UX>
                                    <UX type="para" className="sr-only" aria-hidden="true" id="resetannoucmenetid" aria-Live="assertive" aria-atomic="true"></UX>
                                    <UX
                                        id="workflowsearchid"
                                        type="button"
                                        mode="primary"
                                        className="primary-button"
                                        buttonType="submit"
                                        labelKey="search"></UX>
                                </UX>
```

---

## ADA FIX (button) from app/src/Pages/Benefits/NonMonetary/Appeal/AppealWithDraw/#index.root.jsx
BEFORE:
```jsx
                                        labelKey="withdrawalacceptancevalidate"></UX>
                                </UX>
                            </UX>
                        </UX>

                        <UX type="row">
                        <p class="sr-only" id="nxtid" aria-hidden="true">{Util.getLabelValue('opensadialog')}</p>
                            <UX type="buttonGroup" className="button-group-right-aligned">
                                <UX
                                    type="button" readOnly={false}
                                    mode="secondary"
                                    className="secondary-button"
                                    click={previousPage}
```
AFTER (ADA compliant):
```jsx
                                        labelKey="withdrawalacceptancevalidate"></UX>
                                </UX>
                            </UX>
                        </UX>

                        <UX type="row">
                            <p class="sr-only" id="nxtid" aria-hidden="true">{Util.getLabelValue('opensadialog')}</p>
                            <UX type="buttonGroup" className="button-group-right-aligned">
                                <UX
                                    type="button" readOnly={false}
                                    mode="secondary"
                                    className="secondary-button"
                                    click={previousPage}
```

---

## ADA FIX (button) from app/src/Pages/Benefits/Claims/Bam/GenerateSample/#Index.root.jsx
BEFORE:
```jsx
                            type="button"
                            mode="secondary"
                            labelKey="resetbtn"
                            className="secondary-button"
                            click={() => {
                                reset();
                            }}></UX>
                        <UX type="button" disabled={AppContext.model.getValue('enable')} mode="primary" className="primary-button" labelKey="submitbtn" click={submit}></UX>
                    </UX>
                </UX>
                <UX type="lineBreak"></UX>
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center dtmb-content-spacing">
                    <UX type="column">
```
AFTER (ADA compliant):
```jsx
                            type="button"
                            mode="secondary"
                            labelKey="resetbtn"
                            className="secondary-button"
                            click={() => {
                                reset();
                            }}
                            ariadescribedby="resetannoucmenetid"></UX>
                        <UX type="para" className="sr-only" aria-hidden="true" id="resetannoucmenetid" aria-Live="assertive" aria-atomic="true"></UX>
                        <UX type="button" disabled={AppContext.model.getValue('enable')} mode="primary" className="primary-button" labelKey="submitbtn" click={submit}></UX>
                    </UX>
                </UX>
                <UX type="lineBreak"></UX>
                <UX type="row" className="col-xl-12 col-md-12 col-sm-12 justify-content-center dtmb-content-spacing">
                    <UX type="column">
```

---

## ADA FIX (button) from app/src/Pages/Benefits/Claims/Bam/GenerateSample/#Index.root.jsx
BEFORE:
```jsx
                            type="button" readOnly={false}
                            mode="secondary"
                            className="secondary-button"
                            labelKey="clearbtn"
                            click={() => {
                                clearFile();
                            }}></UX>
                        <UX
                            type="button"
                            mode="primary"
                            className="primary-button"
                            labelKey="uploadbtn"
                            click={() => {
```
AFTER (ADA compliant):
```jsx
                            type="button" readOnly={false}
                            mode="secondary"
                            className="secondary-button"
                            labelKey="clearbtn"
                            click={() => {
                                clearFile();
                            }}
                            ariadescribedby="clearannoucmenetid"></UX>
                        <UX type="para" className="sr-only" aria-hidden="true" id="clearannoucmenetid" aria-Live="assertive" aria-atomic="true"></UX>
                        <UX
                            type="button"
                            mode="primary"
                            className="primary-button"
                            labelKey="uploadbtn"
                            click={() => {
```

---

## ADA FIX (button) from app/src/Pages/Benefits/Claims/BTQ/BTQDatacollectioninstruments/#index.root.jsx
BEFORE:
```jsx
                            errormessages={{
                                required: 'btq_DCI_dropdown_mandatory_validation',
                            }}
                            labelSubstituteText={labelErrors.translate('dcilbl')}></UX>
                    </UX>
                </UX>
                <UX type="row" className="col-sm-12">
                    <UX type="column" className="col-sm-12">
                        <UX groupAlign="right" type="buttonGroup" className="button-group-right-aligned">
                            <UX
                                type="button" readOnly={false}
                                className="secondary-button"
```
AFTER (ADA compliant):
```jsx
                            errormessages={{
                                required: 'btq_DCI_dropdown_mandatory_validation',
                            }}
                            labelSubstituteText={labelErrors.translate('dcilbl')}></UX>
                    </UX>
                </UX>
                <p className="sr-only" id="openstabid" aria-hidden="true">{appConstants.openstab} </p>
                <UX type="row" className="col-sm-12">
                    <UX type="column" className="col-sm-12">
                        <UX groupAlign="right" type="buttonGroup" className="button-group-right-aligned">
                            <UX
                                type="button" readOnly={false}
                                className="secondary-button"
```

---

## ADA FIX (button) from app/src/Pages/Benefits/Workshare/ClaimantCertification/OtherEmploymentInformation/#index.root.jsx
BEFORE:
```jsx
    };

    let CheckBox = (colData, rowData, index) => {
        return (
            <UX
                id={`selectedFileFormat${rowData.$id}`}
                className="mt-0"
                type="checkbox"
                trueValue={true}
                falseValue={false}
                model={`EmprForCertModel[${rowData.$id - 1}].IsRemoved`}></UX>
        );
    };

    let EditButton = (colData, rowData, index) => {
        return (
            <UX
                key={index}
                className="icon-primary cursor-pointer align-bottom editbutton"
                type="button"
                tabindex="0"
                hyperlink="true"
                click={() => {
                    Navigate.to('/Benefits/Workshare/ClaimantCertification/AddAnotherEmployer', {
                        model: {
                            workshareID: AppContext.model.getValue('workshareID'),
                            weekStartValue: AppContext.model.getValue('weekStartValue'),
                            weekEndValue: AppContext.model.getValue('weekEndValue'),
```
AFTER (ADA compliant):
```jsx
    };

    let CheckBox = (colData, rowData, index) => {
        return (
            <UX
                id={`selectedFileFormat${rowData.$id}`}
                className="mt-0 hideCustomLabel"
                type="checkbox"
                trueValue={true}
                falseValue={false}
                labelKey="removebtn"
                ariaLabelText={Util.getLabelValue('removeLbl') + ' ' + rowData.emprNA}
                model={`EmprForCertModel[${rowData.$id - 1}].IsRemoved`}></UX>
        );
    };

    let EditButton = (colData, rowData, index) => {
        return (
            <UX
                key={index}
                className="icon-primary cursor-pointer align-bottom editbutton"
                type="button"
                tabindex="0"
                hyperlink="true"
                arialabel={Util.getLabelValue('editLbl') + ' ' + rowData.emprNA}
                click={() => {
                    Navigate.to('/Benefits/Workshare/ClaimantCertification/AddAnotherEmployer', {
                        model: {
                            workshareID: AppContext.model.getValue('workshareID'),
                            weekStartValue: AppContext.model.getValue('weekStartValue'),
                            weekEndValue: AppContext.model.getValue('weekEndValue'),
```

---

## ADA FIX (button) from app/src/Pages/Benefits/Claims/Bam/GenerateSample/#Index.root.jsx
BEFORE:
```jsx
                        </UX>
                    ) : (
                        <UX type="section" sectionType="span" className="px-1">
                            <UX type="para" labelKey="nofilechosenlbl"></UX>
                        </UX>
                    )}
                    <UX groupAlign="right" type="buttonGroup" className="button-group-right-aligned">
                        <UX
                            type="button"
                            mode="secondary"
                            className="secondary-button"
                            labelKey="clearbtn"
                            click={() => {
                                resetFile();
                            }}></UX>
                        <UX
                            type="button"
                            mode="primary"
                            className="primary-button"
                            labelKey="uploadbtn"
```
AFTER (ADA compliant):
```jsx
                        </UX>
                    ) : (
                        <UX type="section" sectionType="span" className="px-1">
                            <UX type="para" labelKey="nofilechosenlbl"></UX>
                        </UX>
                    )}
                    <div
  id="clearbutton"
  aria-live="polite"
  className="visually-hidden"
></div>
                    <UX groupAlign="right" type="buttonGroup" className="button-group-right-aligned">
                        <UX
                            type="button"
                            mode="secondary"
                            className="secondary-button"
                            labelKey="clearbtn"
                            click={() => {
                                clearFile();
                            }}></UX>
                        <UX
                            type="button"
                            mode="primary"
                            className="primary-button"
                            labelKey="uploadbtn"
```

---

## ADA FIX (button) from app/src/UXModule/DownloadFile/DownloadFile.jsx
BEFORE:
```jsx
        pdf: 'application/pdf',
    };

    const getHyperLink = () => {
        return props.isLabel ? (
            <UX type="hyperLink" mode="primary" click={() => downloadFileClick()} labelKey={props.label}
                ariaLabel={props.ariaLabel}>
                {props.labelKey}
            </UX>
        ) : (
            <UX
                type="button"
                labelKey={props.label}
                mode="link"
                arialabel={props.arialabel}
                className="m-0 p-0 text-justify download clickhereclass primary-button"
                showDiv={false}
                click={() => downloadFileClick()}></UX>
        );
    };

```
AFTER (ADA compliant):
```jsx
        pdf: 'application/pdf',
    };

    const getHyperLink = () => {
        return props.isLabel ? (
            <UX type="hyperLink" mode="primary" click={() => downloadFileClick()} labelKey={props.label}
                ariaLabel={props.ariaLabel}
                ariaDescribedby={props.ariaDescribedby}>
                {props.labelKey}
            </UX>
        ) : (
            <UX
                type="button"
                labelKey={props.label}
                mode="link"
                arialabel={props.arialabel}
                ariaDescribedby={props.ariaDescribedby}
                className="m-0 p-0 text-justify download clickhereclass primary-button"
                showDiv={false}
                click={() => downloadFileClick()}></UX>
        );
    };

```

---

## ADA FIX (button) from app/src/Pages/Benefits/Claims/ViewAndMaintain/WithdrawClaimRequest/#index.root.jsx
BEFORE:
```jsx
                            <UX
                                type="button"
                                mode="secondary"
                                arialabel="previous"
                                click={() => Navigate.to('/Benefits/ClaimantHome')}
                                labelKey="previous"></UX>
                            <p className="sr-only" id="submitid">
                                opens a dialog
                            </p>
                            <UX
                                type="button"
                                mode="primary"
                                ariadescribedby="submitid"
                                click={() => submitRequest()}
                                labelKey="submit"></UX>
                        </UX>
                    </UX>
                </UX>
            </UX>

```
AFTER (ADA compliant):
```jsx
                            <UX
                                type="button"
                                mode="secondary"
                                arialabel="previous"
                                click={() => Navigate.to('/Benefits/ClaimantHome')}
                                labelKey="previous"></UX>
                            <UX
                                type="button"
                                mode="primary"
                                ariadescribedby="submitid"
                                click={() => submitRequest()}
                                ariaLabelText={Util.getLabelValue('openDialog')}
                                labelKey="submit"></UX>
                        </UX>
                    </UX>
                </UX>
            </UX>

```

---

## ADA FIX (button) from app/src/Pages/Benefits/Monetary/ProtestMonetary/MonetaryProtestRequest/#index.root.jsx
BEFORE:
```jsx
        return (
            <UX
                type="button"
                className="cursor-pointer deletebutton ml-3 col-md-4 ml-xl-5 bold pb-3"
                arialabel={Util.getLabelValue('delete') + ' ' + row.fileName}
                click={() => {
                    deleteDocument(row, index);
                }}>
            </UX>
        );
    };
    const deleteDocument = (row, index) => {
        const para = document.createElement('span');
        para.setAttribute('class', 'sr-only');
        para.id = 'deletefileindex' + { index };
        para.innerText = Util.getLabelValue('deleteSuccess');
        para.setAttribute("aria-live", "assertive");
        para.setAttribute("role", "alert");
        document.querySelector('body').prepend(para);

        const businessDocuments = AppContext.model.getValue('businessDocuments');
        const demodoc = AppContext.model.getValue('protestRequest.upload');
        if (businessDocuments.length === 1 && demodoc.length === 1) {
            AppContext.model.setValue('businessDocuments', []);
            AppContext.model.setValue('protestRequest.upload', []);
            return;
```
AFTER (ADA compliant):
```jsx
        return (
            <UX
                type="button"
                className="cursor-pointer deletebutton ml-3 col-md-4 ml-xl-5 bold pb-3"
                arialabel={Util.getLabelValue('delete') + ' ' + row.fileName}
                click={() => {
                    deleteDocument(row);
                }}>
            </UX>
        );
    };
    const deleteDocument = (row) => {
        const businessDocuments = AppContext.model.getValue('businessDocuments');
        const demodoc = AppContext.model.getValue('protestRequest.upload');
        if (businessDocuments.length === 1 && demodoc.length === 1) {
            AppContext.model.setValue('businessDocuments', []);
            AppContext.model.setValue('protestRequest.upload', []);
            return;
```

---

## ADA FIX (button) from app/src/Pages/Benefits/Monetary/ProtestMonetary/MonetaryProtestRequest/#index.root.jsx
BEFORE:
```jsx
    const gotoPrevious = () => {
        Navigate.goBack();
    };
    const getActionTemplate = (index, row) => {
        return (
            <UX
                type="hyperLink"
                className="cursor-pointer linkPadding"
                click={() => {
                    deleteDocument(row);
                }}>
                Delete
            </UX>
        );
    };
    const deleteDocument = (row) => {
        const businessDocuments = AppContext.model.getValue('businessDocuments');
        const demodoc = AppContext.model.getValue('protestRequest.upload');
        if (businessDocuments.length === 1 && demodoc.length === 1) {
            AppContext.model.setValue('businessDocuments', []);
            AppContext.model.setValue('protestRequest.upload', []);
            return;
```
AFTER (ADA compliant):
```jsx
    const gotoPrevious = () => {
        Navigate.goBack();
    };
    const getActionTemplate = (index, row) => {
        return (
            <UX
                type="button"
                className="cursor-pointer deletebutton ml-3 col-md-4 ml-xl-5 bold pb-3"
                arialabel={Util.getLabelValue('delete') + ' ' + row.fileName}
                click={() => {
                    deleteDocument(row, index);
                }}>
            </UX>
        );
    };
    const deleteDocument = (row, index) => {
        const para = document.createElement('span');
        para.setAttribute('class', 'sr-only');
        para.id = 'deletefileindex' + { index };
        para.innerText = Util.getLabelValue('deleteSuccess');
        para.setAttribute("aria-live", "assertive");
        para.setAttribute("role", "alert");
        document.querySelector('body').prepend(para);

        const businessDocuments = AppContext.model.getValue('businessDocuments');
        const demodoc = AppContext.model.getValue('protestRequest.upload');
        if (businessDocuments.length === 1 && demodoc.length === 1) {
            AppContext.model.setValue('businessDocuments', []);
            AppContext.model.setValue('protestRequest.upload', []);
            return;
```

---

## ADA COMPLIANT PATTERN (button) from tops\src\UXModule\AddressValidationModal\AddressValidationModal.jsx
```jsx
<UX
                            type="button"
                            preIconClass="far fa-2x fa-times-circle"
                            mode="default"
                            click={closeModal}
                            aria-label="Close">
```

---

## ADA COMPLIANT PATTERN (button) from app\src\UXModule\ExperianAutoComplete\ExperianAutoComplete.jsx
```jsx
<UX
                        ref={enterManuallyRef}
                        showIf={invalidSearch || showManuallyEnter || otherCountrySearch}
                        type="button"
                        tabIndex="0"
                        ariaDescribedby={enterManuallyDescId}
                        className="text-decoration-none font-weight-bold ml-0"
                        onKeyDown={handleEnterManuallyKeyDown}
                        mode="primary"
                        preIconClass="fas fa-pen pl-1"
                        click={() => {
                            setShowManuallyEnter(true);
                            showAddressModal(true);
                        }}>
```

---

## ADA COMPLIANT PATTERN (button) from app\src\Pages\AppealConfirmation\#index.root.jsx
```jsx
<UX
                id={`delete_${row.id}`}
                name="test"
                arialabel={Util.getLabelValue('removehdr') + " " + row.partyNA + " " + row.partyLastNA}
                className="icon-primary cursor-pointer deletebutton ml-3"
                useAriaTag="true"
                tabIndex="0"
                type="button"
                symbol="far fa-trash-alt"
                click={() => {
                    deleteNote(row);
                }}>
```

---

## ADA COMPLIANT PATTERN (button) from app\src\Pages\AppealReqInfo\#index.root.jsx
```jsx
<UX
                id={`deleteFileButton_${row.documentId}`}
                symbol="far fa-trash-alt"
                className="individualForm icon-primary cursor-pointer deletebutton"
                useAriaTag="true"
                ariaLabel={Util.getLabelValue('delete') + ' ' + row.fileName}
                arialabel={Util.getLabelValue('delete') + ' ' + row.fileName}
                type="button"
                click={() => { deleteFileIndex(index); }}>
```

---

## ADA COMPLIANT PATTERN (button) from app\src\Pages\InswSearch\#index.root.jsx
```jsx
<UX
                                    id="new"
                                    mode="primary"
                                    size="large"
                                    type="button"
                                    labelKey="newlbl"
                                    click={() => {
                                        createNew();
                                    }}
                                    arialabel={Util.getLabelValue('addCharacteristics')}
                                    aria-disabled="true"
                                    disabled={!AppContext.model.getValue('inswSearchModel.state')}
                                />
```

---

## ADA COMPLIANT PATTERN (button) from app\src\Pages\ViewWorksharePlanDetails\#index.root.jsx
```jsx
<UX
                            type="button"
                            readOnly={false}
                            aria-label={Util.getLabelValue('adempbtn')}
                            role="button"
                            mode="primary"
                            click={ViewEmployee}
                            labelKey="adempbtn">
```

---

## ADA COMPLIANT PATTERN (button) from app\src\Pages\ViewWorksharePlanDetails\#index.root.jsx
```jsx
<UX
                        type="button" readOnly={false}
                        mode="secondary"
                        aria-label={Util.getLabelValue('previousbtn')}
                        role="button"
                        click={Previous}
                        labelKey="previousbtn">
```

---

## ADA COMPLIANT PATTERN (button) from app\src\Pages\WorksharePlanSearch\#index.root.jsx
```jsx
<UX
                        type="button"
                        readOnly={false}
                        mode="secondary"
                        arialabel={Util.getLabelValue('resetarialbl')}
                        ariadescribedby="resetannoucmenetid"
                        aria-describedby="resetannoucmenetid"
                        click={() => {
                            Reset();
                        }}
                        labelKey="Resetlbl"
                    />
```

---

## ADA COMPLIANT PATTERN (button) from app\src\Pages\WorksharePlanSearch\#index.root.jsx
```jsx
<UX
                        type="button"
                        mode="primary"
                        click={modify}
                        labelKey="Modifylbl"
                        arialabel={Util.getLabelValue(
                            'ariaLabelWorkshareplanModifyInWorksharePlanSearch',
                        )}

                        disabled={
                            !AppContext.model.getValue('selectedRow') ||
                            !(
                                AppContext.model.getValue('selectedValue.statusCD') ===
                                appConstants.actv ||
                                AppContext.model.getValue('selectedValue.statusCD') ===
                                appConstants.pend
                            ) ||
                            AppContext.model.getValue('isElig') === false ||
                            AppContext.model.getValue('approvalIn') === false
                        }
                    />
```

---

## ADA COMPLIANT PATTERN (button) from app\src\Pages\WorksharePlanSearch\#index.root.jsx
```jsx
<UX
                        type="button"
                        readOnly={false}
                        mode="primary"
                        click={() => {
                            Navigate.to('/ViewWorksharePlanDetails', {
                                model: {
                                    wksSelectedResult: AppContext.model.getValue('selectedValue'),
                                    workshareID:
                                        AppContext.model.getValue('selectedValue')?.workshareID,
                                    wksReadOnly: true,
                                },
                            });
                        }}
                        labelKey="Viewlbl"
                        arialabel={Util.getLabelValue(
                            'ariaLabelWorkshareplanViewInWorksharePlanSearch',
                        )}

                        disabled={!AppContext.model.getValue('selectedRow')}
                    />
```

---

## ADA COMPLIANT PATTERN (button) from app\src\Pages\WorksharePlanSummary\#index.root.jsx
```jsx
<UX type="button" mode="primary" click={Next} ariaLabel={Util.getLabelValue('arianextsbutton')} labelKey="submitbtnlbl">
```

---

## ADA COMPLIANT PATTERN (button) from app\src\Pages\ViewAndMaintain\PaymentSummary\PaymentSummary.jsx
```jsx
<UX
                    type="button"
                    className={isDisabled ? ' ' : 'fas fa-hcd-pen-icon p-4 align-content-center modifypenbutton'}
                    arialabel={Util.getLabelValue('ModifyEarningsAria') + ' ' + shortDate(getDateMMDDYYYY(row.weekEndDate))}
                    hyperlink="true"
                    useAriaTag="true"
                    tabIndex="0"
                    click={() => {
                        if (!isDisabled) {
                            this.navigateToModifyEarnings(row);
                        }
                    }}>
```

---

## ADA COMPLIANT PATTERN (button) from app\src\Pages\ViewAndMaintain\WithdrawClaimRequest\#index.root.jsx
```jsx
<UX
                                type="button"
                                mode="primary"
                                ariaLabelText={Util.getLabelValue('openDialog')}
                                click={() => submitRequest()}
                                labelKey="submit">
```

---

## ADA COMPLIANT PATTERN (button) from app\src\Pages\ViewAndMaintain\TRA\AddTAAPetition-Non-ColoradoEmployerInformation\#index.root.jsx
```jsx
<UX
                id={`deleteData_${rowData.$id}`}
                type="button"
                model={`SelectForDeletion[${rowData.lineNumber - 1}]`}
                arialabel={Util.getLabelValue('deleterecordlbl') + ' ' + rowData.$id}
                className="icon-primary cursor-pointer deletebutton ml-3"
                symbol="far fa-trash-alt"
                tabIndex="0"
                click={() => {
                    handleSelectedDeleteClicked(rowData);
                }}
                trueValue={rowData}
                falseValue={''}>
```

---

## ADA COMPLIANT PATTERN (button) from app\src\Pages\ViewAndMaintain\TRA\ViewTAATRAInfo\#index.root.jsx
```jsx
<UX
                                    type="button"
                                    readOnly={false}
                                    labelKey="addbtn"
                                    arialabel={Util.getLabelValue(addariaLabel)}
                                    mode="primary"
                                    disabled={
                                        Lift.Application.Security.getProfile().userTP ===
                                        Lift.Application.AppConstants.claimant
                                    }
                                    className="mr-0"
                                    click={() => handleAddClicked(headerName)}>
```

---

## ADA COMPLIANT PATTERN (button) from app\src\Pages\ViewAndMaintain\TRA\ViewTAATRAInfo\#index.root.jsx
```jsx
<UX
                                type="button"
                                readOnly={false}
                                labelKey="addbtn"
                                mode="primary"
                                arialabel={Util.getLabelValue(addariaLabel)}
                                className="mr-0"
                                disabled={
                                    Lift.Application.Security.getProfile().userTP ===
                                    Lift.Application.AppConstants.claimant ||
                                    AppContext.model.getValue(
                                        'tAATRAInfoViewModel.taaEligibilityInfoViewModel',
                                    )?.length === 0
                                }
                                click={() => handleAddClicked(headerName)}>
```

---

## ADA COMPLIANT PATTERN (button) from app\src\Pages\Staff\Administration\RsrcDefMaint\#Index.root.jsx
```jsx
<UX

                type="button" id="editbutton"
                arialabel={"Modify Resource name " + rowData.name + " opens a dialog"}
                tabIndex="0"
                useAriaTag="true"
                symbol="fas fa-pen cursor-pointer"
                click={() => {
                    onModifyRsrcClick(rowData);
                }}>
```

---

## ADA COMPLIANT PATTERN (button) from app\src\Pages\Staff\Administration\RsrcDefMaint\#Index.root.jsx
```jsx
<UX
                type="button" id="deletebutton"
                arialabel={"Delete Resource name " + rowData.name + " opens a dialog"}
                useAriaTag="true"
                tabIndex="0"
                symbol="fas fa-trash-alt cursor-pointer"
                click={() => {
                    setDeleteRsrc(true);
                    AppContext.model.setValue('DeleteRsrc', rowData);
                }}>
```

---

## ADA COMPLIANT PATTERN (button) from app\src\Pages\RTAA\DataPrivacy\Index.jsx
```jsx
<UX
                                            type="button"
                                            readOnly={false}
                                            mode="link"
                                            className="modal-close-btn data-privacy-modal-close"
                                            ariaLabel={closeButtonAriaLabel}
                                            arialabel={closeButtonAriaLabel}
                                            aria-label={closeButtonAriaLabel}
                                            click={() => closeDataPrivacyModal()}
                                        >
```

---

## ADA COMPLIANT PATTERN (button) from app\src\Pages\EligiblityMonetaryIssues\IssueDetails\IssueFactFindingSummary\IssueFactFindingSummary.jsx
```jsx
<UX
            className="icon-primary cursor-pointer blueeditbutton mt-2"
            arialabel={Util.getLabelValue('editnotearialabel1') + " " + row.noteText + " " + Util.getLabelValue('from') + " " + row.createUser}
            type="button"
            hyperlink="true"
            ariadescribedby="opensamodalid"
            useAriaTag="true"
            tabIndex="0"
            click={() => {
                this.redirectToAddNoteEdit(row);
            }}>
```