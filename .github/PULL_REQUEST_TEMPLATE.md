## Summary
<!-- Briefly describe what this PR does and why. -->

## Related Issue
<!-- Closes #... -->

## Type of Change
- [ ] Bug fix
- [ ] New feature / MITRE playbook
- [ ] Documentation update
- [ ] CI / dependency update

## Checklist
- [ ] Preserves the **Zero-Payload Privacy Guarantee** (no file content, keystroke, screenshot pixel, or clipboard string capture)
- [ ] Added or updated tests in `tests/`
- [ ] `DATABASE_URL=sqlite:///./test.db PYTHONPATH=. pytest tests/ -v --tb=short` passes locally
- [ ] `cd frontend && npm run build` passes (if frontend files were modified)
