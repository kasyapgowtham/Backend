# ADA examples for Lift <UX type="navlink">

---

## ADA COMPLIANT PATTERN (navlink) from theme\src\Layout\Navigation\Stepper\Navigator.v2.jsx
```jsx
<UX
                        type="navlink"
                        id={'menulink_' + indexVar}
                        key={indexVar}
                        workflow={node.workflow}
                        to={node.path}
                        role={this.isSubnavVisible(indexVar) ? 'menu' : 'menuitem'}
                        ariaExpanded={ariaExpanded}
                        ariaControls={this.isSubnavVisible(indexVar) ? 'submenu_' + indexVar : null}
                        ariaCurrent={node.currentRoute === 1 ? 'true' : null}
                        ariaLabel={ariaLabel}
                        className="ux-progress-tracker-navnode">
```

---

## ADA COMPLIANT PATTERN (navlink) from theme\src\Layout\Navigation\Stepper\Navigator.v2.jsx
```jsx
<UX
                        type="navlink"
                        key={indexVar}
                        workflow={node.workflow}
                        ariaCurrent={node.currentRoute === 1 ? 'true' : null}
                        role="menuitem"
                        to={node.path}
                        ariaLabel={
                            node.title[this.state.locale] +
                            (node.visited === 1 && node.currentRoute !== 1
                                ? ', Completed'
                                : ', Not Complete')
                        }
                        ariaDescribedby={'menulink_' + indexVar}
                        onClick="{(e) => this.handleMenuClick(e)}">
```

---

## ADA COMPLIANT PATTERN (navlink) from .claude\worktrees\to-column-sorting-72fcb9\theme\src\Layout\Navigation\Stepper\Navigator.v2.jsx
```jsx
<UX
                        type="navlink"
                        id={'menulink_' + indexVar}
                        key={indexVar}
                        workflow={node.workflow}
                        to={node.path}
                        role={this.isSubnavVisible(indexVar) ? 'menu' : 'menuitem'}
                        ariaExpanded={
                            node.subnav ? (this.isSubnavVisible(indexVar) ? 'true' : 'false') : null
                        }
                        ariaControls={this.isSubnavVisible(indexVar) ? 'submenu_' + indexVar : null}
                        ariaCurrent={node.currentRoute === 1 ? 'true' : null}
                        ariaLabel={
                            node.title[this.state.locale] +
                            (!this.isSubnavVisible(indexVar)
                                ? node.visited === 1 && node.currentRoute !== 1
                                    ? ', Completed'
                                    : ', Not Complete'
                                : '')
                        }
                        className="ux-progress-tracker-navnode">
```